"""Replay the published 84-task evaluation packets and check their recorded marks."""

import hashlib
import json
import sys
from collections import Counter

from corpus import COMMIT, ROOT

sys.path.insert(0, str(ROOT / "evaluation"))
import harness

# The three immutable observed batches comprise all discovery, application and correction tasks.
BATCHES = {
    "b2e49172-cf32-4e44-b3fd-4fcb898ec9a3",
    "1f8f1e90-ad27-4aa3-91d6-b0dd718e914d",
    "00869029-0b53-44bb-b1d5-44192bfe51e7",
}


def check():
    cases = {r["id"]: r for r in harness.load_cases()}
    observations = [
        json.loads(s) for s in (ROOT / "evaluation/runs.jsonl").read_text().splitlines()
    ]
    graded = [
        json.loads(s)
        for s in (ROOT / "evaluation/grades.jsonl").read_text().splitlines()
    ]
    trials = {r["run_id"]: r for r in observations if r["session_id"] in BATCHES}
    assert len(trials) == 84
    assert {r["case_id"] for r in trials.values()} == {
        r for r in cases if r.startswith("P-")
    }
    tasks = Counter()
    for run in trials.values():
        c = cases[run["case_id"]]
        assert (
            run["client_exit_code"] == 0
            and run["answer"].strip()
            and run["source_commit"] == COMMIT
        )
        receipt = run["evidence_receipt"]
        path = ROOT / "evaluation/trial-evidence" / (c["id"] + ".txt")
        assert receipt["path"] == path.relative_to(ROOT).as_posix()
        packet = path.read_bytes()
        assert hashlib.sha256(packet).hexdigest() == receipt["sha256"]
        assert (
            hashlib.sha256(
                harness.prompt(c, False, packet.decode()).encode()
            ).hexdigest()
            == run["prompt_sha256"]
        )
        assert (
            harness.source_receipts(ROOT / "source/upstream", c)
            == run["source_receipts"]
        )
        tasks[c["task_type"]] += 1
    reviews = [r for r in graded if r["run_id"] in trials]
    for r in reviews:
        case = cases[r["case_id"]]
        assert r["case_id"] == trials[r["run_id"]]["case_id"]
        assert all(x in (0, 1, 2) for x in r["scores"])
        assert (
            sum(w * s for w, s in zip(case["weights"], r["scores"], strict=True))
            == r["weighted_score"]
        )
        assert r["weighted_max"] == 2 * sum(case["weights"])
        assert all(1 <= i <= len(case["failure_checks"]) for i in r["failure_checks"])
    return {
        "status": "passed",
        "source_revision": COMMIT,
        "questions": len(cases),
        "task_stories_verified": dict(tasks),
        "observed_model_trials_in_these_batches": len(trials),
        "author_side_reviews": len(reviews),
        "sum_of_reviewed_unweighted_marks": sum(sum(r["scores"]) for r in reviews),
        "possible_reviewed_marks": sum(r["max_score"] for r in reviews),
        "flagged_reviewed_responses": sum(bool(r["failure_checks"]) for r in reviews),
        "human_observations": 0,
    }


if __name__ == "__main__":
    print(json.dumps(check(), indent=2))
