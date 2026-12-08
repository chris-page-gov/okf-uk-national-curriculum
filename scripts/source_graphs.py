"""Publish all source statements, including blank-node shapes and catalogue entries, as YAML-LD."""

import gzip
import json

import yaml
from corpus import BLOB, ROOT, SOURCE, digest, json_bytes, value
from rdflib import BNode, Graph
from rdflib.compare import isomorphic, to_canonical_graph


def expanded(graph):
    subjects = {}
    for s, p, o in to_canonical_graph(graph):
        identifier = s.n3() if isinstance(s, BNode) else str(s)
        obj = {"@id": o.n3()} if isinstance(o, BNode) else value(o)
        node = subjects.setdefault(identifier, {"@id": identifier})
        node.setdefault(str(p), []).append(obj)
    for node in subjects.values():
        for k, items in node.items():
            if k != "@id":
                items.sort(key=json_bytes)
    return {
        "@context": {},
        "@graph": [
            {k: subjects[s][k] for k in sorted(subjects[s])} for s in sorted(subjects)
        ],
    }


def distribute(edition):
    from build import compressed, yaml_bytes

    rows = []
    for path in sorted(SOURCE.rglob("*.ttl")):
        name = path.relative_to(SOURCE).as_posix()
        graph = Graph().parse(path, format="turtle")
        document = expanded(graph)
        stem = "data/rdf/" + name.removesuffix(".ttl")
        files = {}
        for ext, body in [
            ("yamlld", yaml_bytes(document)),
            ("jsonld", json_bytes(document)),
        ]:
            target = stem + "." + ext + ".gz"
            encoded = compressed(body)
            edition.put(target, encoded)
            files[ext] = {"path": target, "sha256": digest(encoded)}
        rows.append(
            {
                "file": name,
                "source": BLOB + name,
                "source_sha256": digest(path.read_bytes()),
                "triples": len(graph),
                "representations": files,
            }
        )
    edition.put("data/rdf-sources.json", json_bytes(rows))


def check(root=ROOT):
    inventory = json.loads((root / "data/rdf-sources.json").read_bytes())
    expected = {p.relative_to(SOURCE).as_posix() for p in SOURCE.rglob("*.ttl")}
    if {r["file"] for r in inventory} != expected or len(inventory) != len(expected):
        raise ValueError("RDF file denominator differs")
    for row in inventory:
        src = SOURCE / row["file"]
        records = row["representations"]
        docs = {}
        for ext, r in records.items():
            data = (root / r["path"]).read_bytes()
            if digest(data) != r["sha256"]:
                raise ValueError(r["path"])
            docs[ext] = gzip.decompress(data)
        if yaml.load(docs["yamlld"], Loader=yaml.CSafeLoader) != json.loads(
            docs["jsonld"]
        ):
            raise ValueError("RDF representation mismatch: " + row["file"])
        g = Graph().parse(src, format="turtle")
        actual = Graph().parse(data=docs["jsonld"], format="json-ld")
        if (
            len(g) != row["triples"]
            or digest(src.read_bytes()) != row["source_sha256"]
            or not isomorphic(g, actual)
        ):
            raise ValueError("RDF source mismatch: " + row["file"])
    return {
        "files": len(inventory),
        "file_triples_including_overlaps": sum(r["triples"] for r in inventory),
        "rdf_graph_isomorphism": "passed",
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
