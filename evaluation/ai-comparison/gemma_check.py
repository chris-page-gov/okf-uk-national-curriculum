"""Check retained Gemma requests, responses and additive marks without running a model."""

import hashlib
import json
import re
from datetime import datetime
from pathlib import Path


ARMS = ("initial", "retest", "typed")
BINDINGS = {
    "gemma_client.py", "gemma-observed.jsonl", "gemma-marks.json",
    "cases.json", "typed-cases.json", "marks.json", "typed_client.py",
}


def expect(condition, message):
    if not condition:
        raise ValueError(message)


def check_gemma(directory, case_ids, original_marks):
    from gemma_client import DIGEST, TAG, encode, experiments

    receipt = json.loads((directory / "gemma-receipt.json").read_bytes())
    identity = receipt["model"]
    expect(identity["tag"] == TAG and identity["manifest_sha256"] == DIGEST
           and re.fullmatch(r"[0-9a-f]{64}", DIGEST), "Gemma model identity mismatch")
    expect(BINDINGS <= receipt["sha256"].keys(), "Missing Gemma file binding")
    for filename, digest in receipt["sha256"].items():
        expect(Path(filename).name == filename, "Invalid Gemma binding filename")
        actual = hashlib.sha256((directory / filename).read_bytes()).hexdigest()
        expect(actual == digest, f"Gemma bound file changed: {filename}")

    marks = json.loads((directory / "gemma-marks.json").read_bytes())
    expect(len(case_ids) == len(set(case_ids)) == 5, "Expected five distinct Gemma cases")
    expect([m["case"] for m in marks] == [m["case"] for m in original_marks] == case_ids,
           "Missing or reordered Gemma rubric marks")
    for old, new in zip(original_marks, marks):
        expect(len(old["criteria"]) == 3 and new["criteria"] == old["criteria"],
               f"Gemma marking criteria differ for {old['case']}")
    by_case = {m["case"]: m for m in marks}

    requests = list(experiments())
    for arm in ARMS:
        expect([case for attempt, case, _, _ in requests if attempt == arm] == case_ids,
               f"Gemma {arm} requests must contain all five original cases in order")
    recorded = [json.loads(line) for line in (directory / "gemma-observed.jsonl").read_bytes().splitlines()]
    expect(len(recorded) == len(requests) == len(ARMS) * len(case_ids), "Incomplete Gemma trial")
    for (arm, case, endpoint, payload), row in zip(requests, recorded):
        label = f"Gemma {arm}/{case}"
        expect((row["arm"], row["case"]) == (arm, case), f"{label}: response out of sequence")
        expected_endpoint = "/api/chat" if arm == "typed" else "/api/generate"
        expect(endpoint == expected_endpoint, f"{label}: endpoint must be {expected_endpoint}")
        expect(payload["model"] == TAG and hashlib.sha256(encode(payload)).hexdigest() == row["request_sha256"],
               f"{label}: request binding mismatch")
        answer = row["result"]
        expect(answer["model"] == TAG and answer["done"] is True, f"{label}: wrong model or incomplete response")
        expect(answer["done_reason"] in ("stop", "length"), f"{label}: unsupported completion reason")
        expect(datetime.fromisoformat(answer["created_at"].replace("Z", "+00:00")).tzinfo is not None
               and type(answer["eval_count"]) is int and answer["eval_count"] >= 0,
               f"{label}: incomplete response metadata")
        if endpoint == "/api/chat":
            expect(isinstance(payload.get("messages"), list) and bool(payload["messages"])
                   and answer["message"]["role"] == "assistant", f"{label}: invalid chat exchange")
            content = answer["message"]["content"]
        else:
            expect(isinstance(payload.get("prompt"), str) and bool(payload["prompt"].strip()),
                   f"{label}: invalid generation prompt")
            content = answer["response"]
        expect(isinstance(content, str), f"{label}: missing answer text")
        mark = by_case[case]
        note = mark[f"{arm}_note"]
        expect(isinstance(note, str) and bool(note.strip()), f"{label}: missing assessor note")
        if answer["done_reason"] == "length":
            expect(re.search(r"\b(?:length|cap(?:ped)?|truncat(?:ed|ion)|token limit)\b", note, re.I),
                   f"{label}: mark note must disclose the recorded length stop")
            expect(content.strip() or mark[arm] == [0, 0, 0], f"{label}: marks for an empty capped answer")
            print(f"{label}: recorded length stop ({len(content.strip())} visible characters)")
        else:
            expect(bool(content.strip()), f"{label}: empty answer")

    expect(set(receipt["results"]) == set(ARMS), "Gemma score summary must identify all three arms")
    baseline = json.loads((directory / "receipt.json").read_bytes())["results"]
    for arm in ARMS:
        scores = [m[arm] for m in marks]
        expect(all(isinstance(s, list) and len(s) == 3 and all(type(v) is int and v in (0, 1) for v in s)
                   for s in scores), f"Gemma {arm}: invalid additive scoring units")
        counts = {"awarded": sum(map(sum, scores)), "possible": sum(map(len, scores)),
                  "fully_correct": sum(all(s) for s in scores), "cases": len(scores)}
        totals = receipt["results"][arm]
        expect(counts == totals and all(type(v) is int for v in totals.values()),
               f"Gemma {arm}: incorrect score totals")
        print(f"Gemma {arm}: {counts['awarded']}/{counts['possible']}, "
              f"{counts['fully_correct']}/{counts['cases']} complete "
              f"(earlier trial {baseline[arm]['awarded']}/{baseline[arm]['possible']})")
