"""Build the evidence-linked comparison without modifying upstream assertions."""

import argparse
import json
import re
from collections import defaultdict
from functools import cache
from pathlib import Path

from build import yaml_bytes
from comparison_graph import RELATIONS, semantic
from corpus import (
    ATTRIBUTION,
    COMMIT,
    NS,
    OGL,
    ROOT,
    Corpus,
    N,
    digest,
    json_bytes,
    key,
)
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
    subject_reviews = {r["record"]: r for r in authored("subject-review")}
    if len(subject_reviews) != len(
        authored("subject-review")
    ) or not subject_reviews.keys() <= {key(u) for u in eligible}:
        raise ValueError("Duplicate or unknown subject review record")
    ledger = []
    partitions = defaultdict(
        lambda: {"records": 0, "source_checked": 0, "explicit_ai_candidates": 0}
    )
    for uri in sorted(eligible):
        editorial = judgements.get(key(uri))
        review = subject_reviews.get(key(uri))
        checked = uri in reviewed or editorial is not None or review is not None
        item = record(uri, "source-checked" if checked else "screened")
        if review:
            item["interpretation_authority"] = "Independent editorial review"
            if review["interpretation"] not in {
                "explicit-provision",
                "inferred-opportunity",
            } or review["intent"] not in {
                "about",
                "use",
                "through",
                "create",
                "manage",
            }:
                raise ValueError("Unknown review classification for " + item["id"])
            item.update(
                {k: review[k] for k in ("interpretation", "intent", "rationale")}
            )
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
                group["contextual_reviews"] = group.get("contextual_reviews", 0) + int(
                    review is not None
                )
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
                    "publisher": src["publisher"],
                    "licence": src["licence"],
                    "attribution": src.get("attribution")
                    or src.get("rights_note")
                    or src["publisher"],
                    "type": "competency",
                }
                count += 1
        published = src["published_competency_count"]
        if framework["status"] == "complete" and count != published:
            raise ValueError(
                "Source count differs from competency register for " + src["id"]
            )
        counts[src["id"]] = {
            "count": published,
            "locally_identified": count,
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
        if not set(proposal["related_mappings"]) <= seen:
            raise ValueError("Unknown comparison in proposal")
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
            "not_individually_ingested": counts[ident]["count"] - len(ids),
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
            "absence_rule": "An empty list means no absence has been established. Records outside close reading remain unassessed for implicit provision.",
            "scope": "Named descriptors, guidance, examples, aims and subject practice statements. Subject and stage counts overlap. All explicit lexical candidates were checked. Contextual review selected examples in each available subject and stage. Other possible implicit opportunities remain unassessed.",
        },
        "inventory_sha256": digest((ROOT / "source/inventory.json").read_bytes()),
        "framework_counts": counts,
        "mapping_coverage": coverage,
        "gaps": authored("gaps"),
        "subject_reviews": authored("subject-review"),
        "source_register": authored("source-register"),
        "timeline": authored("timeline"),
        **readiness,
        "bibliography": bibliography,
        **refs,
        "observations": observations,
        "progression": progression,
        "misleading_ai_case": sample,
        "mappings": mappings,
        "curriculum_mapping_coverage": {
            "denominator": len(ledger),
            "as_source": len(
                {e["source"] for e in mappings if e["source"] in curriculum}
            ),
            "as_target": len(
                {e["target"] for e in mappings if e["target"] in curriculum}
            ),
            "mapped": len(
                {
                    i
                    for e in mappings
                    for i in (e["source"], e["target"])
                    if i in curriculum
                }
            ),
        },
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
    labels = {
        "subject": "Subject",
        "stage": "Key stage",
        "domain": "Competency domain",
        "draftStatus": "Curriculum status",
        "classification": "Interpretation",
        "intent": "Learning intent",
        "publisher": "Publisher",
    }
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
        for field in (
            "edition",
            "locator",
            "draftStatus",
            "sourceLocator",
            "targetLocator",
            "publisher",
            "rights",
            "method",
            "assumption",
            "recommendation",
            "objective",
            "activity",
            "safeguards",
            "limitations",
        ):
            value = node.get(field)
            if value:
                label = {
                    "draftStatus": "Curriculum status",
                    "sourceLocator": "Source locator",
                    "targetLocator": "Target locator",
                }.get(field, field.capitalize())
                content.extend(
                    [
                        label
                        + " · "
                        + (", ".join(value) if isinstance(value, list) else str(value)),
                        "",
                    ]
                )
        if node.get("licence"):
            content.extend(["[Source licence](" + node["licence"]["@id"] + ")", ""])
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
            "semantic_facets": {
                key.lower(): node[key] for key in labels if node.get(key)
            },
            "source_path": route,
            "section": "records",
            "core_role": "concept",
            "frontmatter": frontmatter,
            "tags": [kind],
            "body": "\n".join(content) + "\n",
        }
    if len(set(routes.values())) != len(routes):
        raise ValueError("Duplicate Explorer route")
    graph_by_id = {n["@id"]: n for n in graph}
    edges = []
    for node in graph:
        subject = node["@id"]
        for predicate, (label, inverse) in RELATIONS.items():
            values = node.get(predicate, [])
            for value in values if isinstance(values, list) else [values]:
                target = value["@id"]
                native = predicate.startswith("nc:")
                cited = node.get("evidence") or graph_by_id[target].get("evidence", [])
                url = cited[0]["@id"] if cited else NS + "docs/ai-comparison/README.md"
                edges.append(
                    {
                        "id": root
                        + "#edge-"
                        + digest(json_bytes([subject, predicate, target]))[:24],
                        "source": routes[subject],
                        "source_iri": subject,
                        "target": routes[target],
                        "target_iri": target,
                        "predicate": str(N[predicate[3:]])
                        if predicate.startswith("nc:")
                        else root + "#" + predicate,
                        "kind": predicate,
                        "label": label,
                        "inverse_label": inverse,
                        "assertion_status": "official" if native else "editorial",
                        "assertion_scope": "real-world",
                        "authority": {
                            "class": "official" if native else "editorial",
                            "label": "Department for Education · consultation draft"
                            if native
                            else "Independent curriculum comparison",
                            "source": url,
                        },
                        "evidence": [{"url": r["@id"]} for r in cited]
                        or [{"url": url}],
                        "rights": {
                            "source": OGL if native else NS + "LICENSE_DECISIONS.md",
                            "assertion": ATTRIBUTION
                            if native
                            else "Source-specific terms and attribution are recorded for each framework.",
                        },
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
            "semantic_facet_presentation": {
                "schema": "okf-semantic-facets.v1",
                "facets": [{"key": k.lower(), "label": v} for k, v in labels.items()],
            },
            "description": "Independent framework comparisons and consultation proposals",
            "okf_version": "0.3",
        },
        "nodes": nodes,
        "edges": edges,
    }


def query(kind, identifier="", offset=0, limit=12):
    path = "data/ai-comparison.json"
    raw = (ROOT / path).read_bytes()
    if (
        digest(raw)
        != json.loads((ROOT / "validation/digests/data-plane.json").read_bytes())[path]
    ):
        raise ValueError("Checksum mismatch: " + path)
    doc = json.loads(raw)
    if offset < 0 or not 1 <= limit <= 30:
        raise ValueError("Use a non-negative offset and a limit from 1 to 30")
    if kind == "overview":
        return {
            "edition": doc["edition"],
            "framework_counts": doc["framework_counts"],
            "mapping_coverage": doc["mapping_coverage"],
            "curriculum_mapping_coverage": doc["curriculum_mapping_coverage"],
            "consultation": doc["consultation"],
            "unresolved_contributors": doc["unresolved_contributors"],
            "coverage": {
                k: v for k, v in doc["coverage"].items() if k != "by_subject_stage"
            },
            "views": [
                "mapping",
                "audit",
                "partitions",
                "subject-review",
                "progression",
                "statement",
                "frameworks",
                "competencies",
                "timeline",
                "source_register",
                "gaps",
                "sources",
                "references",
                "initiatives",
                "proposals",
                "observations",
                "contributors",
                "scenarios",
                "recommendations",
            ],
        }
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
    elif kind == "frameworks":
        rows = [
            {
                **{
                    k: v
                    for k, v in r.items()
                    if k not in ("domains", "knowledge_statements")
                },
                "counts": doc["framework_counts"][r["source"]],
                "domains": [d["title"] for d in r["domains"]],
                "next_view": "competencies",
                "identifier": r["source"],
            }
            for r in doc[kind]
            if not identifier or r["source"] == identifier
        ]
    elif kind == "competencies":
        rows = [
            r
            for r in doc["nodes"].values()
            if r.get("type") == "competency"
            and (not identifier or identifier in (r["id"], r["framework"], r["domain"]))
        ]
    elif kind == "partitions":
        rows = [
            r
            for r in doc["coverage"]["by_subject_stage"]
            if not identifier or identifier in (r["subject"], r["stage"])
        ]
    elif kind == "progression":
        rows = [
            {
                "group": r["group"],
                "next_view": "statement",
                "statements": [
                    {k: s[k] for k in ("id", "label", "status", "source")}
                    for s in r["statements"]
                ],
            }
            for r in doc[kind]
            if not identifier or identifier in [r["group"]["id"], *r["group"]["stage"]]
        ]
    elif kind == "statement":
        rows = [
            s
            for r in doc["progression"]
            for s in r["statements"]
            if not identifier
            or identifier == s["id"]
            or identifier in r["group"]["stage"]
        ]
    elif kind in {"audit", "subject-review"}:
        rows = [
            r
            for r in doc["ledger"]
            if (kind == "audit" or "interpretation" in r)
            if not identifier
            or identifier in r["subject"]
            or identifier in r["stage"]
            or identifier
            in [
                r["id"],
                r.get("interpretation"),
                r.get("intent"),
                r.get("screening_decision"),
            ]
        ]
    elif kind in {
        "sources",
        "timeline",
        "source_register",
        "gaps",
        "proposals",
        "observations",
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
                r.get("status"),
                r.get("group", {}).get("id"),
                *r.get("group", {}).get("stage", []),
            }
        ]
    else:
        raise ValueError("Unknown comparison view")
    # Budget for serialised records leaves space for MCP envelope and pagination.
    page = []
    size = 0
    for row in rows[offset : offset + limit]:
        length = len(json_bytes(row))
        if size + length > 16000:
            if not page:
                raise ValueError(
                    "Comparison record exceeds the retrieval budget: "
                    + str(row.get("id"))
                )
            break
        page.append(row)
        size += length
    end = offset + len(page)
    return {
        "edition": doc["edition"],
        "view": kind,
        "records": page,
        "record_bytes": size,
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
