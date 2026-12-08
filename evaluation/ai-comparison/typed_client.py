"""Prepare typed evidence or replay five original questions on a local llama.cpp server."""

import argparse
import hashlib
import json
from pathlib import Path
from urllib.request import Request, urlopen

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODEL = "Qwen3-4B-Q4_K_M"
SYSTEM = (
    "Answer the original question from the JSON evidence provided. Address every part in at most "
    "four sentences. For a claim give its record ID or named study. Preserve which source, "
    "publication stage, legal status, population and outcome each field belongs to. "
    "An editorial interpretation has its own author and authority. Do not generalise beyond "
    "the stated scope. If the records cannot establish a claim, say so."
)


def selected(record, keys):
    return {key: record[key] for key in keys}


def cards():
    data = json.loads((ROOT / "data/ai-comparison.json").read_bytes())
    sources = {s["id"]: s for s in data["sources"]}
    ledger = {r["id"]: r for r in data["ledger"]}
    studies = {r["id"]: r for r in data["observations"]}
    questions = json.loads((HERE / "cases.json").read_bytes())["cases"]
    stage_one = data["progression"][0]["statements"]
    statement = next(r for r in stage_one if r["id"] == data["misleading_ai_case"]["id"])
    review = next(r for r in data["subject_reviews"] if r["record"].endswith("c454fb86"))
    proposal = next(r for r in data["proposals"] if r["id"] == "creativity-ks1")
    record_fields = ["id", "types", "stage", "status", "label", "description", "source"]
    evidence = {
        "editions": [
            selected(sources[k], ["id", "title", "edition", "published_competency_count", "url"])
            for k in ("oecd-review", "oecd-final")
        ],
        "statement-example": [
            selected(r, record_fields)
            for r in (statement, statement["examples"][0], ledger["guidance-dbf01348"])
        ],
        "inference": {
            "curriculum_descriptor": selected(ledger[review["record"]], record_fields),
            "editorial_review": review,
            "ledger_scope": selected(data["coverage"], ["scope", "confirmed_absences", "absence_rule"]),
        },
        "evidence": [
            selected(studies[k], ["id", "type", "method", "finding", "limitations", "url"])
            for k in ("bastani-high-school", "kestin-tutor")
        ],
        "proposal": selected(proposal, ["id", "title", "stage", "author", "authority", "status", "objective", "activity", "assessment"]),
    }
    return [{"id": q["id"], "question": q["prompt"].split("\n\n", 1)[0], "evidence": evidence[q["id"]]}
            for q in questions if "retest_of" not in q]


def request(case):
    return {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": case["question"] + "\n\n" + json.dumps(case["evidence"], ensure_ascii=False, indent=2)},
        ],
        "stream": False, "temperature": 0, "seed": 42, "max_tokens": 300,
        "chat_template_kwargs": {"enable_thinking": False},
    }


def body(case):
    return json.dumps(request(case), ensure_ascii=False).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, help="Use an already running loopback server to replay the saved evidence")
    args = parser.parse_args()
    if args.port is None:
        print(json.dumps(cards(), ensure_ascii=False, indent=2))
        return
    for case in json.loads((HERE / "typed-cases.json").read_bytes()):
        raw = body(case)
        req = Request(f"http://127.0.0.1:{args.port}/v1/chat/completions", data=raw,
                      headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=90) as response:
            result = json.load(response)
        print(json.dumps({"case": case["id"], "request_sha256": hashlib.sha256(raw).hexdigest(),
                          "result": result}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
