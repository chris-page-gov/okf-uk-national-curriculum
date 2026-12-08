"""Check the published artefacts against the original Turtle, including every qualified edge."""

import gzip
import json
import sys
from collections import Counter, defaultdict
from urllib.parse import quote

import yaml
from corpus import COMMIT, ID, ROOT, SOURCE, Corpus, N, digest, json_bytes
from curriculum import Reader
from jsonschema import Draft202012Validator, FormatChecker
from rdflib import OWL, RDF, BNode, Graph, URIRef
from referencing import Registry, Resource


def require(condition, message):
    if not condition:
        raise ValueError(message)


def schema(name):
    return Draft202012Validator(
        json.loads((ROOT / name).read_bytes()), format_checker=FormatChecker()
    )


def read(path):
    data = (ROOT / path).read_bytes()
    return json.loads(gzip.decompress(data) if str(path).endswith(".gz") else data)


def verify_hashes(hashes):
    for name, expected in hashes.items():
        require(
            digest((ROOT / name).read_bytes()) == expected, "Changed bytes: " + name
        )


def check_contracts():
    locked = read("source/explorer-lock.json")["producer_contract_schemas"]
    verify_hashes(locked)
    registry = Registry().with_resources(
        (document["$id"], Resource.from_contents(document))
        for document in (read(name) for name in locked)
    )
    domain = yaml.safe_load((ROOT / "domain-profile/profile.yaml").read_bytes())
    require(
        domain == read("domain-profile/profile.json"), "Domain profile formats differ"
    )
    for name, value in (
        (
            "profiles/bundle-wiki/v2/repository-contract.schema.json",
            read("okf.semantic.json"),
        ),
        (
            "profiles/publication-method/v1/repository-publication.schema.json",
            read("okf.publication.json"),
        ),
        ("profiles/authoring/v2/domain-profile.schema.json", domain),
    ):
        require(name in locked, "Missing schema lock: " + name)
        Draft202012Validator(
            read(name), registry=registry, format_checker=FormatChecker()
        ).validate(value)


def check():
    check_contracts()
    c = Corpus()
    reader = Reader()
    expected_hashes = read("source/inventory.json")["files"]
    require(
        expected_hashes
        == {
            p.relative_to(SOURCE).as_posix(): digest(p.read_bytes())
            for p in SOURCE.rglob("*")
            if p.is_file()
        },
        "Source lock mismatch",
    )
    verify_hashes(reader.manifest["sha256"])
    verify_hashes(read("validation/explorer-files.json"))
    registry = read("data/iri-routes.json")
    independent = {
        s
        for s, t in c.graph.subject_objects(RDF.type)
        if isinstance(s, URIRef)
        and (
            (
                str(s).startswith(N)
                and (
                    t in {OWL.ObjectProperty, OWL.DatatypeProperty, OWL.Class}
                    or str(t).startswith(N)
                )
            )
            or (str(s).startswith(ID) and str(t).startswith(N))
        )
    }
    require(
        {str(s) for s in independent} == set(registry),
        "Unrepresented typed source subject",
    )
    require(
        len(reader.by_key) == len(independent) == len(set(registry.values())),
        "Record identity mismatch",
    )
    require(
        set(registry.values())
        == {
            p.relative_to(ROOT / "bundle").as_posix()
            for p in (ROOT / "bundle/records").glob("*.md")
        },
        "Markdown coverage mismatch",
    )
    expected = {
        (s, p, o) for s, p, o in c.graph if s in independent and o in independent
    }
    reconstructed = set()
    semantic_ids = {}
    nodes = set()
    validator = schema("profiles/bundle-wiki/v1/semantic-assertion.schema.json")
    for path in sorted((ROOT / "data/linked").glob("*.jsonld.gz")):
        raw = gzip.decompress(path.read_bytes())
        part = json.loads(raw)
        plain = path.with_name(path.name.replace(".jsonld.gz", ".yamlld")).read_bytes()
        packed = path.with_name(path.name.replace(".jsonld.", ".yamlld.")).read_bytes()
        require(plain == gzip.decompress(packed), "Plain and compressed YAML differ")
        y = yaml.load(plain, Loader=yaml.CSafeLoader)
        require(y == part, "YAML-LD and JSON-LD differ: " + path.name)
        graph = Graph().parse(data=raw, format="json-ld")
        for item in part["@graph"]:
            subject = URIRef(item["@id"])
            if "predicate" not in item:
                require(
                    subject in independent and subject not in nodes, "Unexpected node"
                )
                nodes.add(subject)
                for p, o in c.graph.predicate_objects(subject):
                    if not isinstance(o, BNode):
                        require(
                            (subject, p, o) in graph,
                            "Missing source triple: " + str(subject),
                        )
                continue
            validator.validate(item)
            triple = tuple(URIRef(item[k]) for k in ("source", "predicate", "target"))
            sha = digest(json_bytes([str(t) for t in triple]))
            require(
                item["@id"].endswith("/" + sha)
                and triple in expected
                and triple not in reconstructed,
                "Invalid or repeated assertion",
            )
            require(
                triple in graph and (subject, RDF.type, RDF.Statement) in graph,
                "Missing qualified or direct statement",
            )
            for predicate, term in zip(
                (RDF.subject, RDF.predicate, RDF.object), triple
            ):
                require(
                    set(graph.objects(subject, predicate)) == {term},
                    "Reification differs",
                )
            for proof in item["evidence"]:
                source = proof["source_artifact"]
                require(
                    source in c.triple_files[triple]
                    and proof["source_sha256"] == expected_hashes[source]
                    and proof["source_value_sha256"] == sha
                    and proof["source_field"] == str(triple[1])
                    and proof["url"] == c.citations[triple[0], source],
                    "Source binding differs: " + item["@id"],
                )
            require(
                {e["source_artifact"] for e in item["evidence"]}
                == set(c.triple_files[triple]),
                "Missing source occurrence",
            )
            semantic_ids[item["@id"]] = item
            reconstructed.add(triple)
    require(
        reconstructed == expected and nodes == independent,
        "Full graph reconciliation failed",
    )
    runtime = read("data/explorer/runtime.json")
    schema("profiles/runtime/relationship-runtime-manifest.schema.json").validate(
        runtime
    )
    locator = read(runtime["route_locator"]["path"])
    schema("profiles/runtime/relationship-route-locator.schema.json").validate(locator)
    validate_row = schema("profiles/runtime/relationship-runtime-row.schema.json")
    validate_bucket = schema(
        "profiles/runtime/relationship-route-locator-bucket.schema.json"
    )
    added = set()
    incident = defaultdict(lambda: [set(), set()])
    for chunk in runtime["planes"][0]["chunks"]:
        records = read(chunk["path"])
        require(
            len(records) == chunk["count"]
            and digest((ROOT / chunk["path"]).read_bytes()) == chunk["sha256"],
            "Runtime chunk mismatch",
        )
        for row in records:
            validate_row.validate(row)
            a = semantic_ids[row["id"]]
            require(
                row["id"] not in added and row["assertion_id"] == a["@id"],
                "Duplicate runtime row",
            )
            added.add(row["id"])
            for k in a.keys() - {"source", "target", "@id", "@type"}:
                require(row[k] == a[k], "Runtime metadata differs: " + k)
            for k in ("source", "target"):
                require(
                    row[k] == registry[a[k]] and row[k + "_iri"] == a[k],
                    "Runtime identity differs",
                )
                incident[row[k]][0].add(row["id"])
                incident[row[k]][1].add(chunk["path"])
    require(added == set(semantic_ids), "Runtime coverage differs")
    committed = set()
    for bucket in locator["buckets"]:
        part = read(bucket["path"])
        validate_bucket.validate(part)
        for entry in part["routes"]:
            route = entry["route"]
            ids, paths = incident[route]
            require(
                digest(route.encode())[:2] == bucket["bucket"]
                and route not in committed,
                "Route in incorrect or duplicate bucket",
            )
            committed.add(route)
            commitment = entry["planes"][0]
            require(
                sorted(paths) == entry["chunks"] == commitment["chunks"]
                and len(ids) == commitment["assertions"]
                and digest(json_bytes(sorted(ids)).rstrip(b"\n"))
                == commitment["assertion_ids_sha256"],
                "Incident commitment mismatch",
            )
    require(committed == set(incident), "Missing route commitments")
    facets = Counter()
    projected = set()
    for row in reader.rows:
        rec = reader.read(row[0])
        s = URIRef(rec["iri"])
        require(
            row[1] == rec["title"] and row[3] == rec["facets"],
            "Reader catalogue differs",
        )
        facets.update(rec["facets"].keys())
        for p, slug in rec["out"]:
            o = c.by_key[slug]
            predicate = URIRef(reader.predicates[p]["iri"])
            projected.add((s, predicate, o))
            require([p, row[0]] in reader.read(slug)["in"], "Incoming link differs")
    require(projected == expected, "Reader edge coverage differs")
    labels = read("data/explorer/labels.json")
    label_routes = {entry["route"]: entry["label"] for entry in labels["entries"]}
    require(
        len(label_routes) == len(labels["entries"]), "Duplicate endpoint label route"
    )
    for chunk in sorted((ROOT / "data/explorer").glob("records-*.json.gz")):
        for record in read(chunk):
            require(bool(label_routes.get(record["route"])), "Missing record label")
            for kind, field in (
                ("format", "formats"),
                ("topic", "topics"),
                ("tag", "tags"),
            ):
                for value in record[field]:
                    route = kind + "/" + quote(value, safe="")
                    require(
                        label_routes.get(route) == value,
                        "Missing metadata label: " + route,
                    )

    return {
        "revision": COMMIT,
        "source_files": len(c.files),
        "rdf_union_triples": len(c.graph),
        "markdown_concepts": len(independent),
        "semantic_assertions": len(reconstructed),
        "expanded_direct_and_reified_triples_checked": len(reconstructed),
        "runtime_rows": len(added),
        "bound_incident_routes": len(committed),
        "isolated_routes": len(independent) - len(committed),
        "labelled_explorer_endpoints": len(label_routes),
        "source_field_note": "Named-to-named edges receive qualified assertions. Original Turtle also preserves blank nodes, language, datatypes, DCAT and SHACL.",
        "scope": "Deterministic structural and provenance checks. Classroom and human marking are recorded separately.",
    }


if __name__ == "__main__":
    result = check()
    if "--record" in sys.argv:
        (ROOT / "validation/graph.json").write_bytes(json_bytes(result))
    print(json.dumps(result, indent=2))
