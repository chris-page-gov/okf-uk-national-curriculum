"""Replay the frozen persona prompts with a pinned, local Gemma 4 12B Instruct model."""

import argparse
import hashlib
import json
import uuid
from pathlib import Path
from urllib.request import Request, urlopen

import harness

HERE = Path(__file__).resolve().parent
TAG = "gemma4:12b-it-q4_K_M"
DIGEST = "6114515d63c17436a7c0417d82820ac65ad643e2806c5a3c89cb62846436ed0b"
OPTIONS = {
    "temperature": 0.1,
    "top_p": 0.9,
    "seed": 42,
    "num_ctx": 4096,
    "num_predict": 320,
}


def rows(name):
    return [json.loads(line) for line in (HERE / name).read_bytes().splitlines()]


def sha(data):
    return hashlib.sha256(data).hexdigest()


def packets():
    cases = json.loads((HERE / "persona-cases.json").read_bytes())["cases"]
    runs = {r["run_id"]: r for r in rows("runs.jsonl")}
    first = {
        r["case_id"]: runs[r["original_run_id"]] for r in rows("remediation-runs.jsonl")
    }
    if len(cases) != 84 or {c["id"] for c in cases} != first.keys():
        raise ValueError("Expected the 84 original persona questions")
    for case in cases:
        previous = first[case["id"]]
        relative = f"evaluation/trial-evidence/{case['id']}.txt"
        evidence = (HERE.parent / relative).read_bytes()
        text = harness.prompt(case, False, evidence.decode())
        if previous["evidence_receipt"] != {
            "path": relative,
            "sha256": sha(evidence),
        } or previous["prompt_sha256"] != sha(text.encode()):
            raise ValueError(f"Changed baseline evidence or prompt for {case['id']}")
        sources = harness.source_receipts(HERE.parent / "source/upstream", case)
        if sources != previous["source_receipts"] or any(
            not row["sha256"] for row in sources
        ):
            raise ValueError(f"Changed pinned sources for {case['id']}")
        payload = {
            "model": TAG,
            "messages": [{"role": "user", "content": text}],
            "options": OPTIONS,
            "stream": False,
            "think": False,
        }
        yield case, previous, json.dumps(payload, ensure_ascii=False).encode()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True)
    parser.add_argument("--case", help="Replay just this case ID")
    args = parser.parse_args()
    base = f"http://127.0.0.1:{args.port}/api"
    with urlopen(base + "/tags", timeout=15) as response:
        if not any(
            m["name"] == TAG and m["digest"] == DIGEST
            for m in json.load(response)["models"]
        ):
            raise SystemExit("Install the exact Gemma tag and digest before replay")
    with urlopen(base + "/version", timeout=15) as response:
        runtime = json.load(response)["version"]
    prepared = [(c, p, raw) for c, p, raw in packets() if args.case in (None, c["id"])]
    if not prepared:
        raise SystemExit("Unknown case")
    for case, previous, raw in prepared:
        request = Request(
            base + "/chat", data=raw, headers={"Content-Type": "application/json"}
        )
        with urlopen(request, timeout=600) as response:
            result = json.load(response)
        if result.get("model") != TAG or result.get("done") is not True:
            raise ValueError(f"Incomplete call for {case['id']}")
        answer = result["message"]["content"]
        metadata = {key: value for key, value in result.items() if key != "message"}
        run = {
            "schema": "curriculum-gemma-persona-run.v1",
            "run_id": str(uuid.uuid4()),
            "case_id": case["id"],
            "original_run_id": previous["run_id"],
            "source_commit": previous["source_commit"],
            "evidence_receipt": previous["evidence_receipt"],
            "source_receipts": previous["source_receipts"],
            "prompt_sha256": previous["prompt_sha256"],
            "request_sha256": sha(raw),
            "manifest_sha256": DIGEST,
            "runtime_version": runtime,
            "result": metadata,
            "answer": answer,
        }
        print(json.dumps(run, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
