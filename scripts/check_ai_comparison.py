"""Check the comparison's identity, scoped evidence and machine query boundaries."""

import json

import yaml
from ai_comparison import MISLEADING, PRIMARY, build, query
from comparison_graph import BASE, RELATIONS
from corpus import COMMIT, ROOT, N
from jsonschema import Draft202012Validator, FormatChecker
from rdflib import RDF, Dataset, URIRef


def check():
    doc = build()
    assert doc["curriculum_commit"] == COMMIT
    assert doc["normative_status"] == "consultation draft"
    assert doc["current_statutory_computing"].startswith("https://www.gov.uk/")
    first = doc["progression"][0]
    misleading = next(r for r in first["statements"] if r["id"] == MISLEADING)
    assert misleading["source"].endswith("#L818")
    assert misleading["status"] == ["Draft statutory content"]
    (example,) = misleading["examples"]
    assert example["id"] == "example-e464b43d"
    assert example["status"] == ["Draft non-statutory content"]
    assert example["source"].endswith("#L1432")
    assert [len(p["statements"]) for p in doc["progression"]] == [4, 6, 7, 2]
    for stage in doc["progression"]:
        assert all(
            s["status"] == ["Draft statutory content"] for s in stage["statements"]
        )
    guidance = {
        r["id"]: r
        for p in doc["progression"]
        for s in p["statements"]
        for r in s["guidance"]
    }
    for ident, stage in PRIMARY.items():
        assert guidance[ident]["stage"] == [stage]
        assert (
            "not required to operate AI tools independently"
            in guidance[ident]["description"][0]
        )
        assert guidance[ident]["status"] == ["Draft non-statutory content"]
    assert {k: v["count"] for k, v in doc["framework_counts"].items()} == {
        "unesco-students": 12,
        "unesco-teachers": 15,
        "oecd-final": 19,
        "oecd-review": 22,
        "anthropic-fluency": 4,
    }
    for source in doc["sources"]:
        assert source["url"].startswith("https://") and source["licence"].startswith(
            "https://"
        )
        assert source["locator"] and source["retrieved_at"]
        assert len(source["sha256"] or "") == 64 or source.get("access")
    ledger = doc["ledger"]
    assert (
        len({r["id"] for r in ledger})
        == len(ledger)
        == doc["coverage"]["semantic_inventory"]
    )
    assert len({s for record in ledger for s in record["subject"]}) == 17
    assert not doc["coverage"]["confirmed_absences"]
    assert {r["audit_status"] for r in ledger} == {"screened", "source-checked"}
    for edge in doc["mappings"]:
        assert all(s["url"] and s["locator"] and s["edition"] for s in edge["sources"])
        for ident in (edge["source"], edge["target"]):
            first_page = query("mapping", ident, limit=30)
            matches = {r["id"] for r in first_page["records"]}
            while edge["id"] not in matches and first_page["next_offset"] is not None:
                first_page = query(
                    "mapping", ident, offset=first_page["next_offset"], limit=30
                )
                matches.update(r["id"] for r in first_page["records"])
            assert edge["id"] in matches
    assert len(doc["proposals"]) == 4
    assert all(len(r["assessment"]) == 3 and r["safeguards"] for r in doc["proposals"])
    page = query("audit", offset=30, limit=4)
    assert len(page["records"]) == 4 and page["next_offset"] == 34
    assert page["total"] == len(ledger) and page["omitted"] == page["total"] - 4
    reviews = doc["subject_reviews"]
    partitions = doc["coverage"]["by_subject_stage"]
    assert len([r for r in partitions if r["stage"] != "Unassigned key stage"]) == 57
    assert all(
        r["contextual_reviews"]
        for r in partitions
        if r["stage"] != "Unassigned key stage"
    )
    assert len(reviews) == len({r["record"] for r in reviews})
    assert all(
        row["interpretation"] in ("inferred-opportunity", "explicit-provision")
        for row in reviews
    )
    assert len(query("audit", "illustrative-creating-with-ai")["records"]) >= 1
    assert all(
        r["status"] == ["Draft non-statutory content"]
        for r in query("audit", "illustrative-creating-with-ai")["records"]
    )
    assert query("subject-review", "create")["total"] > 0
    assert doc["framework_counts"]["oecd-review"]["locally_identified"] == 22
    for kind, count in (
        ("unesco-students", 12),
        ("unesco-teachers", 15),
        ("oecd-final", 19),
        ("anthropic-fluency", 4),
    ):
        assert query("competencies", kind)["total"] == count
    for ident, coverage in doc["mapping_coverage"].items():
        endpoints = {
            v
            for m in doc["mappings"]
            for v in (m["source"], m["target"])
            if doc["nodes"][v].get("framework") == ident
        }
        assert coverage["covered_competencies"] == len(endpoints)
        assert (
            coverage["covered_competencies"]
            + len(coverage["unmapped"])
            + coverage["not_individually_ingested"]
            == coverage["denominator"]
        )
    assert [r["status"] for r in doc["contributors"]].count(
        "confirmed by appointed organisation"
    ) == 4
    assert doc["unresolved_contributors"] and all(
        c["source"].startswith("https://") for c in doc["contributors"]
    )
    assert all(
        r["assumption"] and r["evidence"] and r["recommendation"]
        for r in doc["scenarios"]
    )
    assert (
        "bastani-high-school"
        in next(
            r
            for r in doc["recommendations"]
            if r["id"] == "assess-independent-transfer"
        )["evidence"]
    )
    assert (
        "creativity-ks3"
        in next(
            r for r in doc["recommendations"] if r["id"] == "add-creativity-progression"
        )["evidence"]
    )
    assert all(row["evidence"] for row in doc["proposals"])
    assert query("gaps", "not-assessed")["total"] == 2
    assert query("gaps", "insufficient-evidence")["total"] == 2
    assert query("gaps", "absent-within-audited-scope")["total"] == 0
    for query_view, target in (
        ("competencies", ""),
        ("mapping", ""),
        ("statement", ""),
        ("audit", "Music"),
    ):
        loaded = []
        position = 0
        while position is not None:
            result = query(query_view, target, offset=position, limit=30)
            assert (
                len(
                    json.dumps(
                        result, ensure_ascii=False, separators=(",", ":")
                    ).encode()
                )
                <= 17000
            )
            assert result["omitted"] + len(result["records"]) == result["total"]
            loaded.extend(r["id"] for r in result["records"])
            position = result["next_offset"]
        assert len(set(loaded)) == len(loaded) == result["total"]
    for invalid in ((-1, 12), (0, 0), (0, 31)):
        try:
            query("overview", offset=invalid[0], limit=invalid[1])
        except ValueError:
            pass
        else:
            raise AssertionError("Invalid page accepted")
    linked = json.loads((ROOT / "data/ai-comparison.jsonld").read_bytes())
    assert yaml.safe_load((ROOT / "data/ai-comparison.yamlld").read_bytes()) == linked
    dataset = Dataset()
    dataset.parse(data=json.dumps(linked), format="json-ld")
    graph = dataset.graph(URIRef(linked["@id"]))
    assert (URIRef(misleading["iri"]), N.hasExample, URIRef(example["iri"])) in graph
    assert (URIRef(example["iri"]), URIRef(BASE + "draftStatus"), None) in graph
    ids = {n["@id"] for n in linked["@graph"]}
    assert len(ids) == len(linked["@graph"])
    entities = [node for node in linked["@graph"] if "route" in node]
    assertions = [node for node in linked["@graph"] if "assertion_status" in node]
    validator = Draft202012Validator(
        json.loads(
            (
                ROOT / "profiles/bundle-wiki/v1/semantic-assertion.schema.json"
            ).read_bytes()
        ),
        format_checker=FormatChecker(),
    )
    for edge in assertions:
        validator.validate(edge)
        triple = tuple(
            URIRef(edge[field]) for field in ("source", "predicate", "target")
        )
        assert triple in graph
        assert (URIRef(edge["@id"]), RDF.subject, triple[0]) in graph
    for node in entities:
        for field in RELATIONS.keys() & node.keys():
            targets = node[field] if isinstance(node[field], list) else [node[field]]
            assert all(t["@id"] in ids for t in targets)
    types = [node["@type"] for node in linked["@graph"]]
    assert types.count("ai:Competency") == 72
    assert types.count("ai:LearningExpectation") == 57
    assert (
        types.count("ai:LearningObjective") == 27
        and types.count("ai:AssessmentExample") == 13
    )
    descriptor = json.loads((ROOT / "data/ai-comparison-explorer.json").read_bytes())
    assert len(descriptor["nodes"]) == len(entities)
    assert len(descriptor["edges"]) == len(assertions)
    assert len({edge["id"] for edge in descriptor["edges"]}) == len(descriptor["edges"])
    for edge in descriptor["edges"]:
        for field in ("source", "target"):
            assert descriptor["nodes"][edge[field]]["iri"] == edge[field + "_iri"]
        assert edge["evidence"] and edge["authority"]["label"]
    assert (
        len([e for e in descriptor["edges"] if e["predicate"] == str(N.hasExample)]) > 0
    )
    print(f"Comparison evidence validated across {len(ledger):,} records")


if __name__ == "__main__":
    check()
