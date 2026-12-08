"""Check the comparison's identity, scoped evidence and machine query boundaries."""

import json

import yaml
from ai_comparison import MISLEADING, PRIMARY, build, query
from corpus import COMMIT, ROOT
from rdflib import Graph, URIRef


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
        "oecd-review": None,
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
            assert edge["id"] in {r["id"] for r in query("mapping", ident)["records"]}
    assert len(doc["proposals"]) == 4
    assert all(len(r["assessment"]) == 3 and r["safeguards"] for r in doc["proposals"])
    page = query("audit", offset=30, limit=4)
    assert len(page["records"]) == 4 and page["next_offset"] == 34
    assert page["total"] == len(ledger) and page["omitted"] == page["total"] - 4
    for path in ("data/ai-comparison.jsonld", "data/ai-comparison.yamlld"):
        source = (ROOT / path).read_bytes()
        linked = (
            yaml.safe_load(source) if path.endswith("yamlld") else json.loads(source)
        )
        graph = Graph().parse(data=json.dumps(linked), format="json-ld")
        assert (
            URIRef(example["iri"]) not in graph.all_nodes()
        )  # The example is not a mapped competency.
        assert URIRef(misleading["iri"]) in graph.all_nodes()
    print(f"Comparison evidence validated across {len(ledger):,} records")


if __name__ == "__main__":
    check()
