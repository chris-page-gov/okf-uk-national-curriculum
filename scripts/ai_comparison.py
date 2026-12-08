"""Build the evidence-linked comparison without modifying upstream assertions."""

import argparse
import json
import re
from collections import defaultdict
from functools import cache
from pathlib import Path

from build import yaml_bytes
from corpus import COMMIT, NS, ROOT, Corpus, N, digest, json_bytes, key
from rdflib import DCTERMS, RDF

AUTHOR = ROOT / "source/editorial/ai-comparison"
EDITION = "2026-12-08"
CLASSES = {
    "equivalent",
    "substantially-aligned",
    "partially-aligned",
    "related-but-distinct",
    "not-applicable",
    "insufficient-evidence",
    "not-assessed",
    "absent-within-audited-scope",
}
CATEGORIES = {
    "ai-explicit": r"\bartificial intelligence\b|\bai\b|\bmachine learning\b|\bgenerative\b|\bagentic\b",
    "creative": r"\bcreativ\w*|\bdesign\w*|\bimagin\w*|\bcompos\w*",
    "evidence": r"\bevidence\b|\bjudg\w*|\bverif\w*|\bmisinformation\b|\breliab\w*",
    "problem-solving": r"\bproblem.solving\b|\bevaluat\w*|\bexperiment\w*",
    "participation": r"\baccessib\w*|\bcollaborat\w*|\bbias\b|\bprivacy\b|\bsecur\w*",
}
PRIMARY = {
    "guidance-dbf01348": "Key Stage 1",
    "guidance-071b40d5": "Key Stage 2",
}
MISLEADING = "contentdescriptor-understand-that-information-produced-by-ai-technology-may-d0206bb4"


def authored(name):
    return json.loads((AUTHOR / (name + ".json")).read_bytes())


@cache
def evidence():
    corpus = Corpus()
    graph = corpus.graph

    def record(uri, classification="screened"):
        description = sorted(map(str, graph.objects(uri, DCTERMS.description)))
        return {
            "id": key(uri),
            "iri": str(uri),
            "label": corpus.titles[uri],
            "description": description,
            "types": corpus.types[uri],
            "edition": COMMIT,
            "source": corpus.cite(uri),
            **{
                k: corpus.facets[uri].get(k, []) for k in ("subject", "stage", "status")
            },
            "audit_status": classification,
        }

    progression = []
    reviewed = set()
    for stage in range(1, 5):
        group = corpus.by_key[
            f"contentgroup-ks{stage}-computing-artificial-intelligence-ai-777f4a09"
        ]
        statements = []
        for item in sorted(set(graph.objects(group, N.includesContentDescriptor))):
            entry = record(item, "source-checked")
            reviewed.add(item)
            for predicate, label in (
                (N.hasExample, "examples"),
                (N.hasSupportingGuidance, "guidance"),
            ):
                linked = sorted(set(graph.objects(item, predicate)))
                entry[label] = [record(uri, "source-checked") for uri in linked]
                reviewed.update(linked)
            statements.append(entry)
        progression.append(
            {"group": record(group, "source-checked"), "statements": statements}
        )
    types = (
        N.ContentDescriptor,
        N.Example,
        N.SupportingGuidance,
        N.Aim,
        N.SubjectPracticeStatement,
    )
    eligible = {uri for kind in types for uri in graph.subjects(RDF.type, kind)}
    terms = {
        name: re.compile(pattern, re.IGNORECASE) for name, pattern in CATEGORIES.items()
    }
    judgements = authored("screening")
    ledger = []
    partitions = defaultdict(
        lambda: {"records": 0, "source_checked": 0, "explicit_ai_candidates": 0}
    )
    for uri in sorted(eligible):
        editorial = judgements.get(key(uri))
        checked = uri in reviewed or editorial is not None
        item = record(uri, "source-checked" if checked else "screened")
        if editorial:
            item["screening_decision"] = editorial
        item["signals"] = [
            name
            for name, pattern in terms.items()
            if pattern.search(" ".join([item["label"], *item["description"]]))
        ]
        for subject in item["subject"] or ["Unassigned subject"]:
            for stage in item["stage"] or ["Unassigned key stage"]:
                group = partitions[subject, stage]
                group["records"] += 1
                group["source_checked"] += checked
                group["explicit_ai_candidates"] += "ai-explicit" in item["signals"]
        if "ai-explicit" in item["signals"] and not checked:
            raise ValueError("Unadjudicated explicit AI candidate: " + item["id"])
        ledger.append(item)
    if not judgements.keys() <= {
        r["id"] for r in ledger if "ai-explicit" in r["signals"]
    }:
        raise ValueError(
            "A recorded screening judgement falls outside the candidate set"
        )
    return (
        progression,
        ledger,
        [
            {"subject": subject, "stage": stage, **counts}
            for (subject, stage), counts in sorted(partitions.items())
        ],
    )


def build():
    progression, ledger, partitions = evidence()
    refs = authored("frameworks")
    sources = {row["id"]: row for row in refs["sources"]}
    nodes = {}
    counts = {}
    for framework in refs["frameworks"]:
        src = sources[framework["source"]]
        count = 0
        for domain in framework["domains"]:
            for competency in domain["competencies"]:
                ident = competency["id"]
                if ident in nodes:
                    raise ValueError("Duplicate competency " + ident)
                nodes[ident] = {
                    **competency,
                    "edition": src["edition"],
                    "framework": src["id"],
                    "domain": domain["title"],
                    "source": src["url"],
                    "type": "competency",
                }
                count += 1
        counts[src["id"]] = {
            "count": count if framework["status"] == "complete" else None,
            "status": framework["status"],
        }
    observations = authored("observations")
    for observation in observations:
        nodes[observation["id"]] = {
            **observation,
            "label": observation["title"],
            "edition": observation["date"],
            "source": observation["url"],
        }
    curriculum = {row["id"]: row for row in ledger}
    mappings = []
    seen = set()
    for ident, start, end, relation, rationale in authored("crosswalks"):
        if ident in seen or relation not in CLASSES or start == end:
            raise ValueError("Invalid mapping " + ident)
        seen.add(ident)
        endpoints = [
            nodes.get(value)
            or {
                **curriculum[value],
                "locator": curriculum[value]["source"].split("#")[-1],
            }
            for value in (start, end)
        ]
        mappings.append(
            {
                "id": ident,
                "source": start,
                "target": end,
                "classification": relation,
                "direction": "source-to-target",
                "sources": [
                    {
                        "url": row["source"],
                        "locator": row["locator"],
                        "edition": row["edition"],
                    }
                    for row in endpoints
                ],
                "rationale": rationale,
                "confidence": "moderate",
                "method": "Evidence comparison v1",
                "author": "Independent curriculum analysis by Codex",
                "date": EDITION,
                "review_status": "editorial-review-only",
                "subject": sorted(
                    {s for row in endpoints for s in row.get("subject", [])}
                ),
                "stage": sorted({s for row in endpoints for s in row.get("stage", [])}),
                "status": sorted(
                    {s for row in endpoints for s in row.get("status", [])}
                ),
                "domain": sorted(
                    {row["domain"] for row in endpoints if "domain" in row}
                ),
            }
        )
    proposals = authored("proposals")
    for proposal in proposals:
        if not set(proposal["evidence"]) <= nodes.keys():
            raise ValueError("Unknown proposal evidence")
    readiness = authored("readiness")
    bibliography = authored("bibliography")
    proposal_ids = {row["id"] for row in proposals}
    for item in readiness["scenarios"] + readiness["recommendations"]:
        if not set(item["evidence"]) <= nodes.keys() | proposal_ids | seen:
            raise ValueError("Unknown readiness evidence")
    coverage = {}
    for framework in refs["frameworks"]:
        ident = framework["source"]
        ids = {k for k, v in nodes.items() if v.get("framework") == ident}
        linked = {
            endpoint
            for edge in mappings
            for endpoint in (edge["source"], edge["target"])
            if endpoint in ids
        }
        coverage[ident] = {
            "source_as_subject": len(
                {edge["source"] for edge in mappings if edge["source"] in ids}
            ),
            "source_as_object": len(
                {edge["target"] for edge in mappings if edge["target"] in ids}
            ),
            "covered_competencies": len(linked),
            "denominator": counts[ident]["count"],
            "unmapped": sorted(ids - linked),
            "unmapped_status": "not-assessed",
        }
    sample = next(row for row in ledger if row["id"] == MISLEADING)
    no_classes = ["screened", "source-checked"]
    return {
        "schema": "curriculum-ai-comparison.v1",
        "edition": EDITION,
        "curriculum_commit": COMMIT,
        "jurisdiction": "England",
        "normative_status": "consultation draft",
        "current_statutory_computing": "https://www.gov.uk/government/publications/national-curriculum-in-england-computing-programmes-of-study/national-curriculum-in-england-computing-programmes-of-study",
        "coverage": {
            "semantic_inventory": len(ledger),
            "source_checked": sum(
                r["audit_status"] == "source-checked" for r in ledger
            ),
            "candidate_records": sum("ai-explicit" in r["signals"] for r in ledger),
            "by_subject_stage": partitions,
            "states": no_classes,
            "confirmed_absences": [],
            "scope": "Named descriptors, guidance, examples, aims and subject practice statements. Counts can overlap between subject and stage partitions. Signals are lexical triage. Other record types and implicit competencies remain unassessed.",
        },
        "inventory_sha256": digest((ROOT / "source/inventory.json").read_bytes()),
        "framework_counts": counts,
        "mapping_coverage": coverage,
        **readiness,
        "bibliography": bibliography,
        **refs,
        "observations": observations,
        "progression": progression,
        "misleading_ai_case": sample,
        "mappings": mappings,
        "nodes": {
            **nodes,
            **{
                cid: curriculum[cid]
                for edge in mappings
                for cid in (edge["source"], edge["target"])
                if cid in curriculum
            },
        },
        "proposals": proposals,
        "ledger": ledger,
    }


def semantic(data):
    base = NS + "data/ai-comparison.yamlld"
    nodes = data["nodes"]

    def iri(ident):
        return nodes.get(ident, {}).get("iri") or base + "#" + ident

    endpoint_nodes = [
        {
            "@id": iri(ident),
            "@type": "ai:" + row.get("type", "curriculum-record"),
            "label": row["label"],
            "edition": row["edition"],
            "evidence": [{"@id": row["source"]}],
        }
        for ident, row in nodes.items()
    ]
    framework_nodes = [
        {
            "@id": iri(source["id"]),
            "@type": "ai:Framework",
            "label": source["title"],
            "edition": source["edition"],
            "evidence": [{"@id": source["url"]}],
            "licence": {"@id": source["licence"]},
        }
        for source in data["sources"]
    ]
    domain_nodes = []
    for framework in data["frameworks"]:
        for domain in framework["domains"]:
            route = framework["source"] + "-" + domain["id"]
            domain_nodes.append(
                {
                    "@id": iri(route),
                    "@type": "ai:CompetencyDomain",
                    "label": domain["title"],
                    "framework": {"@id": iri(framework["source"])},
                    "contains": [{"@id": iri(x["id"])} for x in domain["competencies"]],
                }
            )
    assertions = [
        {
            "@id": iri(edge["id"]),
            "@type": "ai:EditorialMapping",
            "from": {"@id": iri(edge["source"])},
            "to": {"@id": iri(edge["target"])},
            "classification": edge["classification"],
            "rationale": edge["rationale"],
            "evidence": [{"@id": s["url"]} for s in edge["sources"]],
        }
        for edge in data["mappings"]
    ]
    proposals = [
        {
            "@id": iri(p["id"]),
            "@type": "ai:IndependentProposal",
            "label": p["title"],
            "rationale": p["objective"],
            "informedBy": [{"@id": iri(x)} for x in p["evidence"]],
        }
        for p in data["proposals"]
    ]
    readiness = [
        {
            "@id": iri(row["id"]),
            "@type": "ai:" + kind,
            "label": row["label"],
            "informedBy": [{"@id": iri(endpoint)} for endpoint in row["evidence"]],
        }
        for group, kind in (
            ("scenarios", "FutureScenario"),
            ("recommendations", "ConsultationRecommendation"),
        )
        for row in data[group]
    ]
    return {
        "@context": {
            "ai": base + "#",
            "label": "http://www.w3.org/2000/01/rdf-schema#label",
            "edition": "http://purl.org/dc/terms/hasVersion",
            "evidence": "http://purl.org/dc/terms/source",
            "licence": "http://purl.org/dc/terms/license",
            "@vocab": base + "#",
        },
        "@graph": framework_nodes
        + domain_nodes
        + endpoint_nodes
        + assertions
        + proposals
        + readiness,
    }


def explorer_bundle(data):
    """Project the editorial evidence graph through the existing small-bundle reader."""
    root = NS + "data/ai-comparison.yamlld"
    graph = semantic(data)["@graph"]
    routes = {
        node["@id"]: "records/"
        + node["@id"].rsplit("#", 1)[-1].rsplit("/", 1)[-1]
        + ".md"
        for node in graph
    }
    nodes = {}
    for node in graph:
        iri = node["@id"]
        route = routes[iri]
        kind = node["@type"].removeprefix("ai:")
        title = node.get("label") or route.removeprefix("records/").removesuffix(
            ".md"
        ).replace("-", " ")
        citations = [
            {"id": f"evidence-{i}", "resource": cite["@id"]}
            for i, cite in enumerate(node.get("evidence", ()), 1)
        ]
        frontmatter = {
            "title": title,
            "type": kind,
            "status": "draft",
            "sources": citations,
            "x-iri": iri,
        }
        content = [
            f"# {title}",
            "",
            "Independent curriculum comparison. England consultation source where applicable.",
            "",
        ]
        if node.get("rationale"):
            content.extend([node["rationale"], ""])
        if node.get("classification"):
            content.extend(["Alignment · " + node["classification"], ""])
        if citations:
            content.extend(
                f"- [Source {i}]({cite['resource']})"
                for i, cite in enumerate(citations, 1)
            )
        nodes[route] = {
            **frontmatter,
            "id": route,
            "iri": iri,
            "semantic_iri": iri,
            "source_path": route,
            "section": "records",
            "core_role": "concept",
            "frontmatter": frontmatter,
            "tags": [kind],
            "body": "\n".join(content) + "\n",
        }
    edges = []
    for node in graph:
        subject = node["@id"]
        pairs = (
            ("contains", "contains competency", "belongs to domain"),
            ("framework", "belongs to framework", "has domain"),
            ("from", "maps from", "source of mapping"),
            ("to", "maps to", "target of mapping"),
            ("informedBy", "informed by", "informs"),
        )
        for predicate, label, inverse in pairs:
            values = node.get(predicate, [])
            for value in values if isinstance(values, list) else [values]:
                target = value["@id"]
                edges.append(
                    {
                        "id": root
                        + "#edge-"
                        + digest(json_bytes([subject, predicate, target]))[:24],
                        "source": routes[subject],
                        "source_iri": subject,
                        "target": routes[target],
                        "target_iri": target,
                        "predicate": root + "#" + predicate,
                        "kind": predicate,
                        "label": label,
                        "inverse_label": inverse,
                    }
                )
    return {
        "schema": "okf-explorer-bundle.v0",
        "kind": "okf-bundle",
        "okf_version": "0.3",
        "version": "0.1.0",
        "bundle_id": "england-curriculum-ai-comparison",
        "snapshot": digest(json_bytes(data)),
        "meta": {
            "title": "AI curriculum evidence",
            "description": "Independent framework comparisons and consultation proposals",
            "okf_version": "0.3",
        },
        "nodes": nodes,
        "edges": edges,
    }


def query(kind, identifier="", offset=0, limit=12):
    doc = json.loads((ROOT / "data/ai-comparison.json").read_bytes())
    if kind == "overview":
        return {
            "edition": doc["edition"],
            "framework_counts": doc["framework_counts"],
            "mapping_coverage": doc["mapping_coverage"],
            "consultation": doc["consultation"],
            "coverage": {
                k: v for k, v in doc["coverage"].items() if k != "by_subject_stage"
            },
        }
    if offset < 0 or not 1 <= limit <= 30:
        raise ValueError("Use a non-negative offset and a limit from 1 to 30")
    if kind == "mapping":
        if (
            identifier
            and identifier not in doc["nodes"]
            and not any(e["id"] == identifier for e in doc["mappings"])
        ):
            raise ValueError("Unknown mapping or endpoint")
        rows = [
            dict(
                e,
                source_record=doc["nodes"][e["source"]],
                target_record=doc["nodes"][e["target"]],
            )
            for e in doc["mappings"]
            if not identifier or identifier in (e["id"], e["source"], e["target"])
        ]
    elif kind in {"references", "initiatives"}:
        rows = [
            r
            for r in doc["bibliography"][kind]
            if not identifier or r["id"] == identifier
        ]
    elif kind == "audit":
        rows = [
            r
            for r in doc["ledger"]
            if not identifier
            or identifier in r["subject"]
            or identifier in r["stage"]
            or identifier == r["id"]
        ]
    elif kind in {
        "progression",
        "proposals",
        "observations",
        "frameworks",
        "contributors",
        "scenarios",
        "recommendations",
    }:
        rows = [
            r
            for r in doc[kind]
            if not identifier
            or identifier
            in {
                r.get("id"),
                r.get("source"),
                r.get("stage"),
                r.get("group", {}).get("id"),
                *r.get("group", {}).get("stage", []),
            }
        ]
    else:
        raise ValueError("Unknown comparison view")
    end = offset + limit
    return {
        "edition": doc["edition"],
        "view": kind,
        "records": rows[offset:end],
        "total": len(rows),
        "offset": offset,
        "limit": limit,
        "omitted": min(offset, len(rows)) + max(len(rows) - end, 0),
        "next_offset": end if end < len(rows) else None,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--out", type=Path, default=ROOT)
    args = parser.parse_args()
    result = build()
    linked = semantic(result)
    for filename, content in (
        ("ai-comparison.json", json_bytes(result)),
        ("ai-comparison.yamlld", yaml_bytes(linked)),
        ("ai-comparison.jsonld", json_bytes(linked)),
        ("ai-comparison-explorer.json", json_bytes(explorer_bundle(result))),
    ):
        path = args.out / "data" / filename
        if args.check:
            if path.read_bytes() != content:
                raise SystemExit("Comparison export differs: " + filename)
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    print(
        json.dumps(
            {k: v for k, v in result["coverage"].items() if k != "by_subject_stage"},
            indent=2,
        )
    )
