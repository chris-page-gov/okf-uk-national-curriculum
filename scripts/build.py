"""Build the Markdown bundle, typed linked data and static reader from locked inputs."""

from __future__ import annotations

import argparse
import gzip
import json
from collections import Counter, defaultdict
from io import BytesIO
from pathlib import Path

import yaml
from corpus import (
    ATTRIBUTION,
    BLOB,
    COMMIT,
    NS,
    OGL,
    ROOT,
    SOURCE,
    STAMP,
    Corpus,
    N,
    digest,
    json_bytes,
    key,
    short,
    value,
    words,
)
from rdflib import DCTERMS, OWL, RDF, RDFS, SKOS, BNode, URIRef

OKF = "https://chris-page-gov.github.io/okf-explorer/ns#"
CASE = "contentgroup-ks1-computing-artificial-intelligence-ai-777f4a09"
GENERATED = {"at": STAMP, "by": "curriculum-okf/0.1.0"}
SCOPED = "England's consultation draft for proposed first teaching in 2028. Source edition 0.1.0."
PROFILE = ROOT / "profiles/bundle-wiki/v1"
RESERVED = set("[]\\*_`<>#".strip())


class Yaml(yaml.CSafeDumper):
    def ignore_aliases(self, data):
        return True


def yaml_bytes(obj):
    return yaml.dump(
        obj,
        Dumper=Yaml,
        allow_unicode=True,
        sort_keys=False,
        width=1000,
        default_flow_style=False,
    ).encode()


def compressed(data):
    buf = BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0, compresslevel=6) as writer:
        writer.write(data)
    return buf.getvalue()


def route(iri):
    return "records/" + key(iri) + ".md"


def escape(text):
    return "".join(
        ("\\" + ch) if ch in RESERVED else ch for ch in " ".join(text.split())
    )


def label(c, p):
    native = c.graph.value(p, RDFS.label)
    if native:
        return str(native)
    return {
        RDF.type: "has type",
        SKOS.broader: "broader concept",
        SKOS.narrower: "narrower concept",
        SKOS.inScheme: "in concept scheme",
    }.get(p, words(p))


def inverse(c, p):
    native = c.graph.value(p, OWL.inverseOf) or next(
        c.graph.subjects(OWL.inverseOf, p), None
    )
    if native is not None:
        return label(c, native)
    return {
        RDF.type: "type of",
        SKOS.broader: "narrower concept",
        SKOS.narrower: "broader concept",
        SKOS.inScheme: "scheme contains",
    }.get(p, "incoming · " + label(c, p))


def assertion(c, s, p, o):
    triple = [str(s), str(p), str(o)]
    sha = digest(json_bytes(triple))
    iri = NS + "assertion/" + sha
    evidence = []
    for name in c.triple_files[(s, p, o)]:
        url = c.citations.get((s, name), BLOB + name)
        evidence.append(
            {
                "@id": iri + "/evidence/" + c.files[name],
                "type": "TurtleStatement",
                "url": url,
                "source_artifact": name,
                "source_sha256": c.files[name],
                "source_field": str(p),
                "source_value_sha256": sha,
                "source_value_hash_canonicalization": "UTF-8 compact JSON array of three absolute IRIs plus LF",
                "retrieved_at": STAMP,
            }
        )
    return {
        "@id": iri,
        "@type": ["RelationshipAssertion", "rdf:Statement"],
        "source": str(s),
        "predicate": str(p),
        "target": str(o),
        "kind": short(p),
        "label": label(c, p),
        "inverse_label": inverse(c, p),
        "assertion_status": "official",
        "assertion_scope": "real-world",
        "authority": {
            "class": "official",
            "label": "Department for Education · consultation draft",
            "source": BLOB + "README.md",
        },
        "derivation": NS + "method/transcribed-rdf",
        "observed_at": STAMP,
        "evidence": evidence,
        "rights": {"source": OGL, "assertion": ATTRIBUTION},
    }


def inventory():
    locked = json.loads((ROOT / "source/inventory.json").read_text())
    actual = {
        p.relative_to(SOURCE).as_posix(): digest(p.read_bytes())
        for p in sorted(SOURCE.rglob("*"))
        if p.is_file()
    }
    if locked["files"] != actual or locked["revision"] != COMMIT:
        raise ValueError("Source inventory differs from the pinned snapshot")
    return digest(json_bytes(actual))


def select_walk(c):
    group = c.by_key[CASE]
    scheme = c.graph.value(group, N.isContentGroupOf)
    selected = {
        group,
        scheme,
        c.graph.value(scheme, N.isSchemeOf),
        c.graph.value(scheme, N.coversKeyStage),
    }
    subjects = set(c.graph.objects(group, N.includesContentDescriptor))
    selected.update(subjects)
    for entity in subjects:
        for pred in (
            N.hasExample,
            N.hasSupportingGuidance,
            N.hasStatutoryStatus,
            SKOS.broader,
            N.hasPupilTier,
        ):
            selected.update(c.graph.objects(entity, pred))
    return selected


class Edition:
    def __init__(self, out):
        self.out = out
        self.hashes = {}
        self.registry = {}
        self.walk_nodes = {}
        self.walk_edges = []
        self.index = []
        self.counts = Counter()

    def put(self, path, data):
        dest = self.out / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        self.hashes[path] = digest(data)

    def build(self):
        snapshot = inventory()
        c = Corpus()
        context = json.loads((PROFILE / "semantic-context.jsonld").read_text())[
            "@context"
        ]
        context["RelationshipAssertion"] = {
            "@id": OKF + "RelationshipAssertion",
            "@context": context["assertions"]["@context"],
        }
        context.update({"route": "okf:route", "core_role": "okf:coreRole"})
        selected = select_walk(c)
        graph_parts = defaultdict(list)
        reader_parts = defaultdict(dict)
        incoming = defaultdict(list)
        for s in sorted(c.entities):
            for p, o in c.outgoing(s):
                if o in c.entities:
                    incoming[o].append([short(p), key(s)])
        self.put(
            "bundle/index.md",
            (
                '---\nokf_version: "0.3"\ntitle: Draft national curriculum in England\n---\n\n'
                "# Draft national curriculum in England\n\n" + SCOPED + "\n\n"
                "Choose a subject to follow its programme of study. [Read the source edition]("
                + BLOB
                + "README.md).\n\n"
                + "\n".join(
                    f"- [{escape(c.titles[s])}]({route(s)})"
                    for s in sorted(
                        c.graph.subjects(RDF.type, N.Subject), key=lambda s: c.titles[s]
                    )
                )
                + "\n\n"
                + ATTRIBUTION
                + "\n"
            ).encode(),
        )
        self.put(
            "bundle/log.md",
            b"# Edition history\n\n8 December 2026. First linked edition from source dataset 0.1.0.\n",
        )
        for s in sorted(c.entities):
            slug = key(s)
            path = route(s)
            shard = digest(slug.encode())[:2]
            title = " ".join(c.titles[s].split())
            fields = {}
            links = []
            semantic = {"@id": str(s), "route": path, "core_role": "concept"}
            rows = []
            for p, o in c.outgoing(s):
                if isinstance(o, BNode):
                    continue  # Anonymous OWL/SHACL expressions remain in the lossless source distributions.
                term = value(o)
                semantic.setdefault(str(p), []).append(term)
                fields.setdefault(str(p), []).append(term)
                if o in c.entities:
                    link = assertion(c, s, p, o)
                    rows.append(link)
                    links.append([short(p), key(o)])
                    self.counts["assertions"] += 1
                    if s in selected and o in selected:
                        self.walk_edges.append(
                            {
                                **{
                                    k: v
                                    for k, v in link.items()
                                    if not k.startswith("@")
                                },
                                "id": link["@id"],
                                "source_iri": str(s),
                                "target_iri": str(o),
                                "source": path,
                                "target": route(o),
                            }
                        )
            primary = min(
                c.types[s],
                key=lambda t: (t in ("Concept", "NamedIndividual", "ConceptScheme"), t),
            )
            source_rows = [
                {
                    "id": f"turtle-{i}",
                    "resource": c.citations[s, name],
                    "x-sha256": c.files[name],
                }
                for i, name in enumerate(c.origins[s], 1)
            ]
            meta = {
                "type": primary,
                "title": title,
                "status": "draft",
                "generated": GENERATED,
                "sources": source_rows,
                "x-iri": str(s),
                "x-draft-scope": "England, consultation draft 2028",
            }
            body = ["# " + escape(title), "", SCOPED, "", "## Source values", ""]
            for pred, vals in fields.items():
                for term in vals:
                    if "@value" in term:
                        language = term.get("@language") or short(term.get("@type", ""))
                        body.append(
                            f"- **{escape(label(c, URIRef(pred)))}** ({escape(language or 'literal')}) · {escape(term['@value'])}"
                        )
            body.extend(["", "## Linked records", ""])
            for pred, target in links:
                body.append(
                    f"- {escape(words(pred))} · [{escape(c.titles[c.by_key[target]])}]({target}.md)"
                )
            body.extend(
                ["", "## Evidence", ""]
                + [
                    f"- [Pinned Turtle source {i}]({src['resource']})"
                    for i, src in enumerate(source_rows, 1)
                ]
                + ["", ATTRIBUTION, ""]
            )
            content = "\n".join(body)
            self.put(
                "bundle/" + path,
                b"---\n" + yaml_bytes(meta) + b"---\n\n" + content.encode(),
            )
            graph_parts[shard].extend([semantic, *rows])
            self.registry[str(s)] = path
            reader_parts[shard][slug] = {
                "iri": str(s),
                "title": title,
                "types": c.types[s],
                "fields": fields,
                "source": source_rows,
                "out": links,
                "in": incoming[s],
                "facets": c.facets[s],
            }
            search_text = " ".join(
                str(v)
                for pred in (SKOS.definition, DCTERMS.description, RDFS.comment)
                for v in sorted(c.graph.objects(s, pred))
                if str(v) != title
            )
            self.index.append(
                [slug, title, primary, c.facets[s], shard, search_text, c.types[s]]
            )
            if s in selected:
                self.walk_nodes[path] = {
                    **meta,
                    "id": path,
                    "iri": str(s),
                    "semantic_iri": str(s),
                    "core_role": "concept",
                    "section": "records",
                    "source_path": path,
                    "frontmatter": meta,
                    "body": content,
                    "tags": [primary, *c.facets[s].get("stage", [])],
                }
        self.put("data/iri-routes.json", json_bytes(self.registry))
        self.put("data/search.json", json_bytes(self.index))
        self.put(
            "data/predicates.json",
            json_bytes(
                {
                    short(p): {
                        "iri": str(p),
                        "label": label(c, p),
                        "inverse": inverse(c, p),
                    }
                    for p in set(c.graph.predicates())
                    if any(
                        o in c.entities and s in c.entities
                        for s, o in c.graph.subject_objects(p)
                    )
                }
            ),
        )
        for shard, nodes in sorted(graph_parts.items()):
            document = {"@context": context, "@graph": nodes}
            self.put(f"data/linked/{shard}.jsonld.gz", compressed(json_bytes(document)))
            yaml_document = yaml_bytes(document)
            self.put(f"data/linked/{shard}.yamlld", yaml_document)
            self.put(f"data/linked/{shard}.yamlld.gz", compressed(yaml_document))
            self.put(f"data/records/{shard}.json", json_bytes(reader_parts[shard]))
        qualified = {edge["id"] for edge in self.walk_edges}
        focus_graph = [
            node
            for part in graph_parts.values()
            for node in part
            if node["@id"] in qualified or URIRef(node["@id"]) in selected
        ]
        focus = {"@context": context, "@graph": focus_graph}
        self.put("examples/ai-at-key-stage-1.yamlld", yaml_bytes(focus))
        self.put("examples/ai-at-key-stage-1.jsonld", json_bytes(focus))
        self.put(
            "okf-bundle.json",
            json_bytes(
                {
                    "schema": "okf-explorer-bundle.v0",
                    "version": "0.1.0",
                    "kind": "okf-bundle",
                    "okf_version": "0.3",
                    "bundle_id": "england-curriculum-2028-ai-walkthrough",
                    "snapshot": snapshot,
                    "nodes": self.walk_nodes,
                    "edges": self.walk_edges,
                    "meta": {
                        "title": "AI in key stage 1 computing · England consultation draft",
                        "description": "Worked graph selection from the full curriculum edition.",
                        "okf_version": "0.3",
                    },
                }
            ),
        )
        self.put(
            "data/coverage.json",
            json_bytes(
                {
                    "revision": COMMIT,
                    "source_inventory_sha256": snapshot,
                    "edition": "0.1.0",
                    "status": "England consultation draft",
                    "rdf_union_triples": len(c.graph),
                    "source_files": c.per_file,
                    "core_concepts": len(c.entities),
                    "typed_relationships": self.counts["assertions"],
                    "classes": dict(Counter(t for s in c.entities for t in c.types[s])),
                    "reader_walkthrough": {
                        "records": len(self.walk_nodes),
                        "relationships": len(self.walk_edges),
                    },
                    "denominator": "Typed named nat: and natcurric: subject blocks. Every directed IRI triple between two such records has a qualified assertion. File headers, catalogue and anonymous expressions are available in the original RDF.",
                }
            ),
        )
        from source_graphs import distribute

        distribute(self)
        self.put(
            "data/manifest.json",
            json_bytes(
                {"source_revision": COMMIT, "sha256": dict(sorted(self.hashes.items()))}
            ),
        )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    args = parser.parse_args()
    Edition(args.out).build()


if __name__ == "__main__":
    main()
