"""Verify retained trials, rubric arithmetic, prompt bindings and producer evidence offline."""

import hashlib
import json

from gemma_check import check_gemma
from typed_client import HERE, MODEL, body, cards


def load(name):
    return json.loads((HERE / name).read_bytes())


def lines(name):
    return [json.loads(line) for line in (HERE / name).read_bytes().splitlines()]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    receipt = load("receipt.json")
    required_files = {
        "cases.json", "marks.json", "observed.jsonl", "retest.jsonl", "typed-cases.json",
        "typed-observed.jsonl", "typed-marks.json", "typed_client.py", "replay.py",
    }
    require(set(receipt["sha256"]) == required_files, "Missing input, response, marks or replay binding")
    for name, expected in receipt["sha256"].items():
        require(hashlib.sha256((HERE / name).read_bytes()).hexdigest() == expected, "File changed: " + name)

    pack = load("cases.json")
    initial = [c for c in pack["cases"] if "retest_of" not in c]
    retests = [c for c in pack["cases"] if "retest_of" in c]
    ids = [c["id"] for c in initial]
    require(len(ids) == len(set(ids)) == 5, "Expected five distinct original cases")
    require([c["retest_of"] for c in retests] == ids, "Missing or reordered retest")
    for filename, cases in [("observed.jsonl", initial), ("retest.jsonl", retests)]:
        results = lines(filename)
        require([r["case"] for r in results] == [c["id"] for c in cases], "Incomplete results in " + filename)
        for r in results:
            answer = r["result"]
            require(answer["model"] == pack["model"] and answer["done"] and answer["response"].strip(),
                    "Missing or mismatched Ollama answer")

    typed = load("typed-cases.json")
    require(typed == cards(), "Selected source evidence or original questions differ from the retained typed cases")
    results = lines("typed-observed.jsonl")
    require([c["id"] for c in typed] == [r["case"] for r in results] == ids, "Missing typed case or answer")
    for c, r in zip(typed, results):
        require(hashlib.sha256(body(c)).hexdigest() == r["request_sha256"], "Typed request mismatch: " + c["id"])
        answer = r["result"]
        require(answer["model"] == MODEL and answer["choices"][0]["message"]["content"].strip()
                and answer["choices"][0]["finish_reason"] == "stop", "Missing or incomplete llama.cpp answer")

    original_marks, new_marks = load("marks.json"), load("typed-marks.json")
    require([r["case"] for r in original_marks] == [r["case"] for r in new_marks] == ids, "Missing rubric marks")
    for old, new in zip(original_marks, new_marks):
        require(len(old["criteria"]) == 3 and new["criteria"] == old["criteria"], "Rubric differs: " + old["case"])
    for attempt, table in (("initial", original_marks), ("retest", original_marks), ("typed", new_marks)):
        scores = [r[attempt] for r in table]
        require(all(len(s) == 3 and all(type(v) is int and v in (0, 1) for v in s) for s in scores),
                "Invalid additive scoring units")
        counts = {"awarded": sum(map(sum, scores)), "possible": sum(map(len, scores)),
                  "fully_correct": sum(all(s) for s in scores), "cases": len(scores)}
        require(counts == receipt["results"][attempt], "Incorrect arithmetic for " + attempt)
        print(f"{attempt}: {counts['awarded']}/{counts['possible']}, {counts['fully_correct']}/{len(scores)} complete")

    check_gemma(HERE, ids, original_marks)


if __name__ == "__main__":
    main()
