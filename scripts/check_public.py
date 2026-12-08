"""Compare unauthenticated Pages responses with the exact public Git revision."""

import argparse
import hashlib
import json
import re
from pathlib import Path
from urllib.request import Request, urlopen

from corpus import COMMIT

REPOSITORY = "chris-page-gov/okf-uk-national-curriculum"
BASE = "https://chris-page-gov.github.io/okf-uk-national-curriculum/"
GITHUB = "https://api.github.com/repos/" + REPOSITORY


def fetch(url):
    request = Request(
        url,
        headers={
            "User-Agent": "curriculum-edition-verification/0.1",
            "Accept-Encoding": "identity",
        },
    )
    with urlopen(request, timeout=45) as response:
        return response.read()


def check(revision):
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Supply the full public Git revision")
    repo = json.loads(fetch(GITHUB))
    assert not repo["private"] and repo["default_branch"] == "main"
    tip = json.loads(fetch(GITHUB + "/commits/main"))["sha"]
    assert tip == revision, "Default branch revision changed"
    deployments = json.loads(
        fetch(GITHUB + "/deployments?environment=github-pages&per_page=20")
    )
    deploy = next(d for d in deployments if d["sha"] == revision)
    status = json.loads(fetch(deploy["statuses_url"]))[0]
    assert status["state"] == "success", status["state"]
    raw = f"https://raw.githubusercontent.com/{REPOSITORY}/{revision}/"
    selected = [
        "index.html",
        "ai-comparison.html",
        "web/ai-comparison.js",
        "data/ai-comparison.json",
        "data/ai-comparison.yamlld",
        "data/ai-comparison.jsonld",
        "data/ai-comparison-explorer.json",
        "walkthrough.html",
        "walkthroughs.html",
        "data/walkthroughs.json",
        "data/walkthrough-edges.json.gz",
        "web/walkthroughs.js",
        "web/record-filters.js",
        "web/walkthroughs.css",
        "okf-bundle.yamlld",
        "docs/questions.md",
        "evaluation.html",
        "web/atlas.js",
        "web/evaluate.js",
        "okf-explorer.json",
        "okf-bundle.json",
        "data/manifest.json",
        "data/explorer/runtime.json",
        "data/linked/00.yamlld",
        "data/linked/00.jsonld.gz",
        "examples/personas.yamlld",
        "docs/media/curriculum-atlas.en-GB.vtt",
        "validation/graph.json",
        "evaluation/case-comparisons.md",
        "evaluation/results-summary.md",
        "evaluation/gemma-personas.md",
        "evaluation/gemma-persona-runs.jsonl",
        "evaluation/gemma-persona-assessments.jsonl",
        "evaluation/gemma_persona_client.py",
        "data/walkthrough-comparisons.json",
        "validation/gemma-personas.json",
        "evaluation/blind-model-comparison.md",
        "evaluation/blind-model-runs.jsonl",
        "evaluation/blind-model-assessments.jsonl",
        "evaluation/blind-model-recommendations.json",
        "evaluation/blind-model-weights.json",
        "evaluation/blind_model_client.py",
        "validation/blind-models.json",
        "evaluation/hosted/comparison.md",
        "evaluation/hosted/protocol.md",
        "evaluation/hosted/answers.jsonl",
        "evaluation/hosted/marks.jsonl",
        "evaluation/hosted/calibration.jsonl",
        "evaluation/hosted/recommendations.json",
        "evaluation/hosted/mark.py",
        "evaluation/hosted/packets.py",
        "validation/hosted-models.json",
        "evaluation/baseline-adjudication.jsonl",
        "evaluation/remediation-runs.jsonl",
        "evaluation/remediation-assessments.jsonl",
        "evaluation/follow-up-runs.jsonl",
        "evaluation/follow-up-assessments.jsonl",
        "evaluation/remediation_harness.py",
        "validation/evaluation-trials.json",
        "validation/mcp-answer-retest.json",
        "validation/grounded-client.json",
        "validation/release-manifest.json",
        "source/editorial/timelines.json",
    ]
    files = {}
    for name in selected:
        live = fetch(BASE + name)
        reference = fetch(raw + name)
        if live != reference:
            raise ValueError("Published bytes differ: " + name)
        files[name] = {"bytes": len(live), "sha256": hashlib.sha256(live).hexdigest()}
    descriptor = json.loads(fetch(BASE + "okf-explorer.json"))
    assert descriptor["snapshot"] == COMMIT
    assert (
        descriptor["counts"]["records"] == 7932
        and descriptor["counts"]["relationships"] == 38918
    )
    return {
        "status": "passed",
        "repository": repo["html_url"],
        "visibility": repo["visibility"],
        "default_branch": "main",
        "commit": revision,
        "deployment_id": deploy["id"],
        "deployed_at": status["created_at"],
        "site": BASE,
        "source_revision": COMMIT,
        "counts": descriptor["counts"],
        "files": files,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision")
    parser.add_argument(
        "--output", type=Path, help="Save a copy of the public verification receipt"
    )
    args = parser.parse_args()
    report = json.dumps(check(args.revision), indent=2) + "\n"
    if args.output:
        args.output.write_text(report)
    print(report, end="")
