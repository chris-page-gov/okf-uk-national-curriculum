"""Project the reviewed comparison into a graph with stable named resources."""

import json
from urllib.parse import quote

from build import OKF, PROFILE, assertion
from corpus import NS, Corpus, N, digest, json_bytes
from rdflib import URIRef

BASE = NS + "data/ai-comparison.yamlld#"
FACETS = {
    "subject": "Subject",
    "stage": "Key stage",
    "domain": "Competency domain",
    "draftStatus": "Curriculum status",
    "classification": "Interpretation",
    "intent": "Learning intent",
    "publisher": "Publisher",
}

RELATIONS = {
    "contains": ("contains", "part of"),
    "framework": ("belongs to framework", "has item"),
    "atLevel": ("at progression level", "level for"),
    "drawsOn": ("draws on knowledge", "supports competency"),
    "from": ("maps from", "source of mapping"),
    "to": ("maps to", "target of mapping"),
    "informedBy": ("informed by", "informs"),
    "cites": ("cites", "cited by"),
    "documents": ("documents", "documented in"),
    "evidenceRecord": ("evidence record", "documents evidence for"),
    "examines": ("examines", "examined in"),
    "nc:includesContentDescriptor": (
        "includes content descriptor",
        "included in group",
    ),
    "nc:hasExample": ("has example", "example for"),
    "nc:hasSupportingGuidance": ("has supporting guidance", "guidance for"),
}


def ref(iri):
    return {"@id": iri}


def semantic(data):
    records = {}
    sources = {row["id"]: row for row in data["sources"]}
    curriculum = {row["id"]: row for row in data["ledger"]}

    def iri(ident):
        return curriculum[ident]["iri"] if ident in curriculum else BASE + ident

    def add(ident, kind, label, **fields):
        address = iri(ident)
        if address in records:
            raise ValueError("Duplicate comparison resource " + address)
        node = {"@id": address, "@type": "ai:" + kind, "label": label, **fields}
        records[address] = node
        return node

    def framework_graph(framework):
        fid = framework["source"]
        source = sources[fid]
        provenance = {
            "edition": source["edition"],
            "evidence": [ref(source["url"])],
            "licence": ref(source["licence"]),
            "publisher": source["publisher"],
        }
        edition = add(
            fid,
            "FrameworkEdition",
            source["title"],
            **provenance,
            locator=source["locator"],
            sha256=source["sha256"],
            count=source["published_competency_count"],
            rights=source.get("rights_note")
            or source.get("attribution")
            or source["licence"],
        )
        if framework.get("assessment_guidance"):
            edition["assessmentGuidance"] = framework["assessment_guidance"]

        def component(ident, kind, label, **fields):
            return add(
                ident, kind, label, framework=ref(iri(fid)), **provenance, **fields
            )

        def level_id(level):
            return fid + "-level-" + quote(level.lower(), safe="")

        for level in framework["levels"]:
            component(level_id(level), "ProgressionLevel", level)
        for mode in framework.get("interaction_modes", []):
            component(fid + "-mode-" + mode.lower(), "InteractionMode", mode)
        for item in framework.get("knowledge_statements", []):
            component(
                fid + "-knowledge-" + item["code"],
                "KnowledgeStatement",
                item["summary"],
                locator=item["locator"],
            )

        def competency_graph(item):
            cid = item["id"]
            competency = component(
                cid, "Competency", item["label"], locator=item["locator"]
            )
            if item.get("progression"):
                competency["atLevel"] = ref(iri(level_id(item["progression"])))
            if "knowledge_codes" in item:
                competency["drawsOn"] = [
                    ref(iri(fid + "-knowledge-" + code))
                    for code in item["knowledge_codes"]
                ]
            for kind, field in (("Skill", "skills"), ("Attitude", "attitudes")):
                for label in item.get(field, []):
                    ident = (
                        fid
                        + "-"
                        + field
                        + "-"
                        + quote(label.lower().replace(" ", "-"), safe="")
                    )
                    if iri(ident) not in records:
                        component(ident, kind, label)
                    competency.setdefault("contains", []).append(ref(iri(ident)))

            def detail(suffix, kind, label, locator, **fields):
                ident = cid + "-" + suffix
                component(ident, kind, label, locator=locator, **fields)
                competency.setdefault("contains", []).append(ref(iri(ident)))

            if "objective" in item:
                detail(
                    "objective",
                    "LearningObjective",
                    item["objective"],
                    item["objective_reference"] + " · " + item["locator"],
                )
            if "learning_activity" in item:
                detail(
                    "activity",
                    "LearningActivity",
                    item["learning_activity"],
                    item["locator"],
                )
            for field, kind in (
                ("assessment_example", "AssessmentExample"),
                ("learning_scenario", "ClassroomScenario"),
            ):
                if field in item:
                    example = item[field]
                    fields = (
                        {"atLevel": ref(iri(level_id(example["level"])))}
                        if "level" in example
                        else {}
                    )
                    detail(
                        field.replace("_", "-"),
                        kind,
                        example["summary"],
                        example["locator"],
                        **fields,
                    )
            for level, label in item.get("learner_expectations", {}).items():
                detail(
                    "expectation-" + level.lower(),
                    "LearningExpectation",
                    label,
                    item["locator"],
                    atLevel=ref(iri(level_id(level))),
                )

        for domain in framework["domains"]:
            children = domain["competencies"]
            component(
                fid + "-" + domain["id"],
                "CompetencyDomain",
                domain["title"],
                contains=[ref(iri(c["id"])) for c in children],
            )
            for item in children:
                competency_graph(item)

    for framework in data["frameworks"]:
        framework_graph(framework)

    def curriculum_node(row):
        address = row["iri"]
        if address not in records:
            records[address] = {
                "@id": address,
                "@type": "ai:CurriculumRecord",
                "label": row["label"],
                "edition": row["edition"],
                "evidence": [ref(row["source"])],
                "draftStatus": row["status"],
                "stage": row["stage"],
                "subject": row["subject"],
                "description": row["description"],
                "recordType": row["types"],
            }
        return records[address]

    for row in curriculum.values():
        if row["audit_status"] == "source-checked":
            curriculum_node(row)
    for ident in data["nodes"].keys() & curriculum.keys():
        curriculum_node(curriculum[ident])
    for stage in data["progression"]:
        group = curriculum_node(stage["group"])
        group["nc:includesContentDescriptor"] = [
            ref(s["iri"]) for s in stage["statements"]
        ]
        for stmt in stage["statements"]:
            entry = curriculum_node(stmt)
            for key, predicate in (
                ("examples", "nc:hasExample"),
                ("guidance", "nc:hasSupportingGuidance"),
            ):
                entry[predicate] = [
                    ref(curriculum_node(row)["@id"]) for row in stmt[key]
                ]
    for review in data.get("subject_reviews", []):
        row = curriculum[review["record"]]
        curriculum_node(row)
        add(
            "review-" + row["id"],
            "EditorialSubjectReview",
            row["label"],
            examines=ref(row["iri"]),
            rationale=review["rationale"],
            intent=review["intent"],
            stage=row["stage"],
            subject=row["subject"],
            draftStatus=row["status"],
            classification=review["interpretation"],
            evidence=[ref(row["source"])],
        )
    for row in data["observations"]:
        add(
            row["id"],
            "ResearchFinding",
            row["title"],
            method=row["method"],
            date=row["date"],
            rationale=row["finding"],
            limitations=row["limitations"],
            evidence=[ref(row["url"])],
            locator=row["locator"],
            evidenceType=row["type"],
        )
    for edge in data["mappings"]:
        add(
            edge["id"],
            "EditorialMapping",
            data["nodes"][edge["source"]]["label"]
            + " → "
            + data["nodes"][edge["target"]]["label"],
            **{"from": ref(iri(edge["source"])), "to": ref(iri(edge["target"]))},
            **{
                key: edge[key]
                for key in (
                    "classification",
                    "rationale",
                    "method",
                    "direction",
                    "confidence",
                    "author",
                    "date",
                    "review_status",
                )
            },
            evidence=[ref(s["url"]) for s in edge["sources"]],
            subject=edge["subject"],
            stage=edge["stage"],
            domain=edge["domain"],
            draftStatus=edge["status"],
            sourceLocator=edge["sources"][0]["locator"],
            targetLocator=edge["sources"][1]["locator"],
        )
    for field, kind in (
        ("proposals", "IndependentProposal"),
        ("scenarios", "FutureScenario"),
        ("recommendations", "ConsultationRecommendation"),
    ):
        for row in data[field]:
            add(
                row["id"],
                kind,
                row.get("title") or row["label"],
                informedBy=[
                    ref(iri(i))
                    for i in row["evidence"] + row.get("related_mappings", [])
                ],
                **{
                    k: v
                    for k, v in row.items()
                    if k not in ("id", "evidence", "title", "label", "related_mappings")
                },
            )
    bibliography = data["bibliography"]
    review = bibliography["review"]
    add(
        "review-2025",
        "EvidenceReview",
        review["title"],
        evidence=[ref(review["url"])],
        locator=review["locator"],
        sha256=review["source_sha256"],
        cites=[ref(iri(r["id"])) for r in bibliography["references"]],
    )
    for row in bibliography["references"]:
        add(
            row["id"],
            "CitedWork",
            row["title"],
            author=row["author"],
            date=row["year"],
            rationale=row["appraisal"],
            evidence=[ref(row["url"])],
            evidenceType=row["type"],
        )
    for row in bibliography["initiatives"]:
        add(
            row["id"],
            "EducationInitiative",
            row["name"],
            publisher=row["organisation"],
            audience=row["audience"],
            rationale=row["limits"],
            evidenceType=row["type"],
            evidence=[ref(row["url"])],
        )
    for row in data["contributors"]:
        add(
            row["id"],
            "Contributor",
            row["name"],
            role=row["role"],
            status=row["status"],
            evidence=[ref(row["source"])],
        )

    for row in data["gaps"]:
        add(
            row["id"],
            "EvidenceGap",
            row["question"],
            status=row["status"],
            scope=row["scope"],
            rationale=row["finding"],
            needed=row["needed"],
            informedBy=[ref(iri(key)) for key in row["evidence"]],
        )
    for row in data["timeline"]:
        add(
            row["id"],
            "TimelineEvent",
            row["label"],
            date=row["date"],
            status=row["status"],
            documents=[ref(iri(key)) for key in row["links"]],
            evidence=[ref(row["source"])],
        )
    source_ids = {}
    for row in data["source_register"]:
        ident = "source-" + row["id"]
        add(
            ident,
            "SourceRecord",
            row["title"],
            edition=row["edition"],
            publisher=row["publisher"],
            locator=row["locator"],
            rights=row["rights"],
            sha256=row["sha256"],
            representation=ref(row["representation_url"]),
            retrievedAt=row["retrieved_at"],
            access=row["access"],
            evidence=[ref(row["url"])],
        )
        source_ids[row["url"]] = ident
    for node in records.values():
        if node["@type"] != "ai:SourceRecord":
            node["evidenceRecord"] = [
                ref(iri(source_ids[e["@id"]]))
                for e in node.get("evidence", [])
                if e["@id"] in source_ids
            ]

    context = json.loads((PROFILE / "semantic-context.jsonld").read_bytes())["@context"]
    context["RelationshipAssertion"] = {
        "@id": OKF + "RelationshipAssertion",
        "@context": context["assertions"]["@context"],
    }
    context.update(
        {
            "ai": BASE,
            "@vocab": BASE,
            "nc": str(N),
            "route": "okf:route",
            "meta": {"@id": "ai:readerMetadata", "@type": "@json"},
            "semantic_facets": {"@id": "ai:readerFacets", "@type": "@json"},
            "label": "rdfs:label",
            "edition": "http://purl.org/dc/terms/hasVersion",
            "licence": "http://purl.org/dc/terms/license",
            "evidence": "http://purl.org/dc/terms/source",
        }
    )
    entities = [records[key] for key in sorted(records)]
    for node in entities:
        node["semantic_facets"] = {
            key.lower(): node[key] for key in FACETS if node.get(key)
        }
        node["route"] = (
            "records/" + node["@id"].rsplit("#", 1)[-1].rsplit("/", 1)[-1] + ".md"
        )
    return {
        "@context": context,
        "@id": BASE + "comparison",
        "@type": "okf:Bundle",
        "title": "AI curriculum evidence",
        "meta": {
            "title": "AI curriculum evidence",
            "description": "Independent framework comparisons and consultation proposals",
            "okf_version": "0.3",
            "semantic_facet_presentation": {
                "schema": "okf-semantic-facets.v1",
                "facets": [{"key": k.lower(), "label": v} for k, v in FACETS.items()],
            },
        },
        "okf_version": "0.3",
        "@graph": entities + qualified_links(entities, data),
    }


def qualified_links(entities, data):
    """Bind each editorial projection to its source distribution and each DfE edge to its Turtle."""
    corpus = Corpus()
    dataset_sha = digest(json_bytes(data))
    url = NS + "data/ai-comparison.json"
    observed = "2026-12-08T10:04:49Z"
    assertions = []
    for node in entities:
        source = node["@id"]
        for field, (label, inverse) in RELATIONS.items():
            values = node.get(field, [])
            for item in values if isinstance(values, list) else [values]:
                target = item["@id"]
                if field.startswith("nc:"):
                    assertions.append(
                        assertion(corpus, URIRef(source), N[field[3:]], URIRef(target))
                    )
                    continue
                predicate = BASE + field
                sha = digest(json_bytes([source, predicate, target]))
                ident = BASE + "edge-" + sha
                assertions.append(
                    {
                        "@id": ident,
                        "@type": ["RelationshipAssertion", "rdf:Statement"],
                        "source": source,
                        "target": target,
                        "predicate": predicate,
                        "kind": field,
                        "label": label,
                        "inverse_label": inverse,
                        "assertion_scope": "real-world",
                        "assertion_status": "normalized",
                        "authority": {
                            "class": "derived",
                            "label": "Independent curriculum comparison",
                            "source": url,
                        },
                        "derivation": NS + "scripts/comparison_graph.py",
                        "observed_at": observed,
                        "evidence": [
                            {
                                "@id": ident + "-evidence",
                                "type": "EditorialProjection",
                                "url": url,
                                "source_artifact": "data/ai-comparison.json",
                                "source_sha256": dataset_sha,
                                "source_field": field,
                                "source_value_sha256": sha,
                                "source_value_hash_canonicalization": "UTF-8 compact JSON array of the source, predicate and target IRIs plus LF",
                                "retrieved_at": observed,
                            }
                        ],
                        "rights": {
                            "source": NS + "LICENSE_DECISIONS.md",
                            "assertion": "Independent projection. Each framework has its own attribution and reuse terms.",
                        },
                    }
                )
    return assertions
