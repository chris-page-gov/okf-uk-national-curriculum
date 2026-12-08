"""Publish source-linked personas, tasks and additive criteria as RDF."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.parse import quote

from build import yaml_bytes
from corpus import COMMIT, NS, ROOT, json_bytes
from rdflib import Graph

UPSTREAM = f"https://github.com/oaknational/national-curriculum-dataset/blob/{COMMIT}/"
FRAMEWORK = NS + "evaluation.html"
CONTEXT = {
    "schema": "https://schema.org/",
    "dct": "http://purl.org/dc/terms/",
    "curr": NS + "vocabulary/evaluation#",
    "name": "schema:name",
    "text": "schema:text",
    "walkthrough": {"@id": "schema:subjectOf", "@type": "@id"},
    "taskType": "curr:taskType",
    "weight": "curr:criterionWeight",
    "maxPoints": "curr:maximumWeightedPoints",
    "audience": {"@id": "schema:audience", "@type": "@id"},
    "part": {"@id": "dct:hasPart", "@type": "@id"},
    "source": {"@id": "dct:source", "@type": "@id"},
    "url": {"@id": "schema:url", "@type": "@id"},
}


def build(root):
    inputs = [
        ROOT / "evaluation" / name for name in ("persona-cases.json", "cases.json")
    ]
    roles = {}
    nodes = []
    questions = []
    for file in inputs:
        for case in json.loads(file.read_bytes())["cases"]:
            case_id = case["id"]
            role = (
                case_id.split("-")[1].lower()
                if case_id.startswith("P-")
                else "worked-" + case_id.lower()
            )
            if role not in roles:
                roles[role] = {
                    "@id": FRAMEWORK + "#role-" + role,
                    "@type": "schema:Audience",
                    "name": case["persona"],
                    "url": FRAMEWORK + "?persona=" + quote(case["persona"]),
                    "part": [],
                }
            qid = FRAMEWORK + "#" + case_id
            roles[role]["part"].append(qid)
            facts = []
            for i, (criterion, weight) in enumerate(
                zip(case["expected"], case["weights"], strict=True), 1
            ):
                cid = qid + "-mark-" + str(i)
                facts.append(cid)
                nodes.append(
                    {
                        "@id": cid,
                        "@type": "curr:Criterion",
                        "text": criterion,
                        "weight": weight,
                        "maxPoints": weight * 2,
                    }
                )
            for i, claim in enumerate(case["failure_checks"], 1):
                fid = qid + "-failure-" + str(i)
                facts.append(fid)
                nodes.append(
                    {"@id": fid, "@type": "curr:CriticalFailure", "text": claim}
                )
            questions.append(
                {
                    "@id": qid,
                    "@type": "schema:Question",
                    "text": case["task"],
                    "taskType": case.get("task_type", "worked question"),
                    "audience": roles[role]["@id"],
                    "url": FRAMEWORK + "?case=" + quote(case_id),
                    "walkthrough": NS + "walkthroughs.html?case=" + quote(case_id),
                    "part": facts,
                    "source": [UPSTREAM + s for s in case["sources"]],
                    "maxPoints": 2 * sum(case["weights"]),
                }
            )
    ids = {node["@id"] for node in [*roles.values(), *questions, *nodes]}
    assert len(ids) == len(roles) + len(questions) + len(nodes)
    for node in [*roles.values(), *questions]:
        assert all(target in ids for target in node["part"])
    document = {
        "@context": CONTEXT,
        "@graph": [
            {
                "@id": FRAMEWORK,
                "@type": "schema:CollectionPage",
                "name": "Curriculum evaluation",
                "part": [r["@id"] for r in roles.values()],
            },
            *roles.values(),
            *questions,
            *nodes,
        ],
    }
    path = root / "examples/personas"
    path.parent.mkdir(exist_ok=True, parents=True)
    path.with_suffix(".yamlld").write_bytes(yaml_bytes(document))
    path.with_suffix(".jsonld").write_bytes(json_bytes(document))
    return {
        "source_revision": COMMIT,
        "questions": len(questions),
        "named_scenario_audiences": len(roles),
        "criterion_nodes": sum(n["@type"] == "curr:Criterion" for n in nodes),
        "critical_failure_nodes": sum(
            n["@type"] == "curr:CriticalFailure" for n in nodes
        ),
        "rdf_triples": len(Graph().parse(data=json.dumps(document), format="json-ld")),
        "input_sha256": {
            p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT)
    print(json.dumps(build(parser.parse_args().out), indent=2))
