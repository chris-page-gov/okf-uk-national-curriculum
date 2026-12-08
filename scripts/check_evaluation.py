"""Replay the published 84-task evaluation packets and check their recorded marks."""

import argparse
import hashlib
import json
import sys
from collections import Counter

from corpus import COMMIT, ROOT

sys.path.insert(0, str(ROOT / "evaluation"))
import harness
import remediation_harness

# The three immutable observed batches comprise all discovery, application and correction tasks.
BATCHES = {
    "b2e49172-cf32-4e44-b3fd-4fcb898ec9a3",
    "1f8f1e90-ad27-4aa3-91d6-b0dd718e914d",
    "00869029-0b53-44bb-b1d5-44192bfe51e7",
}


def verify_source_receipts(receipts):
    for receipt in receipts:
        relative = receipt["path"].split("#", 1)[0]
        candidates = [
            ROOT / "source/upstream" / relative,
            ROOT / "evaluation/references/upstream" / relative,
        ]
        source = next((path for path in candidates if path.is_file()), None)
        assert source is not None, f"unresolved source receipt: {relative}"
        assert hashlib.sha256(source.read_bytes()).hexdigest() == receipt["sha256"]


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
    baseline_adjudications = [
        json.loads(s)
        for s in (ROOT / "evaluation/baseline-adjudication.jsonl")
        .read_text()
        .splitlines()
    ]
    remediation_runs = [
        json.loads(s)
        for s in (ROOT / "evaluation/remediation-runs.jsonl").read_text().splitlines()
    ]
    remediation_reviews = [
        json.loads(s)
        for s in (ROOT / "evaluation/remediation-assessments.jsonl")
        .read_text()
        .splitlines()
    ]
    followup_runs = [
        json.loads(s)
        for s in (ROOT / "evaluation/follow-up-runs.jsonl").read_text().splitlines()
    ]
    followup_reviews = [
        json.loads(s)
        for s in (ROOT / "evaluation/follow-up-assessments.jsonl")
        .read_text()
        .splitlines()
    ]
    raw_by_id = {r["run_id"]: r for r in observations}
    baseline_by_run = {
        grade["run_id"]: grade for grade in graded + baseline_adjudications
    }
    for grade in baseline_adjudications:
        case = cases[grade["case_id"]]
        raw = raw_by_id[grade["run_id"]]
        assert raw["case_id"] == grade["case_id"]
        assert raw["answer"].strip()
        assert (
            hashlib.sha256(raw["answer"].encode()).hexdigest() == grade["answer_sha256"]
        )
        assert len(grade["scores"]) == len(case["expected"]) == 3
        assert len(grade["criterion_reasons"]) == 3
        assert all(score in (0, 1, 2) for score in grade["scores"])
        assert grade["weighted_score"] == sum(
            w * score for w, score in zip(case["weights"], grade["scores"], strict=True)
        )
        assert grade["weighted_max"] == 2 * sum(case["weights"])
        assert all(
            1 <= i <= len(case["failure_checks"]) for i in grade["failure_checks"]
        )
        assert all(
            isinstance(reason, str) and reason.strip()
            for reason in grade["criterion_reasons"]
        )
    assert len(baseline_adjudications) == 63
    assert len(remediation_runs) == 84
    assert len(remediation_reviews) == 84
    assert len({r["original_run_id"] for r in remediation_runs}) == 84
    assert len({r["run_id"] for r in remediation_runs}) == 84
    assert {r["case_id"] for r in remediation_runs} == {
        case_id for case_id in cases if case_id.startswith("P-")
    }
    assert {r["remediation_run_id"] for r in remediation_reviews} == {
        r["run_id"] for r in remediation_runs
    }
    assert len(followup_runs) == len(followup_reviews) == 22
    assert len({r["case_id"] for r in followup_runs}) == 22
    assert {r["run_id"] for r in followup_runs} == {
        r["follow_up_run_id"] for r in followup_reviews
    }
    followup_reviews_by_run = {r["follow_up_run_id"]: r for r in followup_reviews}
    remediation_reviews_by_case = {r["case_id"]: r for r in remediation_reviews}
    remediation_by_run = {r["run_id"]: r for r in remediation_runs}
    remediation_review_by_run = {
        r["remediation_run_id"]: r for r in remediation_reviews
    }
    for run in remediation_runs:
        original = raw_by_id[run["original_run_id"]]
        assert run["case_id"] == original["case_id"]
        assert run["client_exit_code"] == 0 and run["answer"].strip()
        assert (
            hashlib.sha256(run["answer"].encode()).hexdigest() == run["answer_sha256"]
        )
        assert run["source_commit"] == COMMIT
        verify_source_receipts(run["source_receipts"])
        original_case = cases[run["case_id"]]
        assert (
            run["evidence_receipt"]["sha256"]
            == hashlib.sha256(
                (ROOT / run["evidence_receipt"]["path"]).read_bytes()
            ).hexdigest()
        )
        assert (
            hashlib.sha256(
                remediation_harness.make_prompt(original).encode()
            ).hexdigest()
            == run["prompt_sha256"]
        )
        assert run["source_receipts"] == original["source_receipts"]
        assert len(original_case["expected"]) == 3
    for review in remediation_reviews:
        case = cases[review["case_id"]]
        run = remediation_by_run[review["remediation_run_id"]]
        assert run["case_id"] == review["case_id"]
        assert review["original_run_id"] == run["original_run_id"]
        assert review["baseline_run_id"] == run["original_run_id"]
        assert review["answer_sha256"] == run["answer_sha256"]
        assert len(review["scores"]) == len(case["expected"]) == 3
        assert len(review["criterion_reasons"]) == 3
        for index, reason in enumerate(review["criterion_reasons"]):
            assert reason["index"] == index
            assert reason["criterion"] == case["expected"][index]
            assert reason["score"] == review["scores"][index]
        assert review["max_score"] == 6
        baseline = baseline_by_run[review["baseline_run_id"]]
        assert review["baseline_scores"] == baseline["scores"]
        assert all(index in range(3) for index in review["fixed_criterion_indices"])
        assert all(index in range(3) for index in review["residual_criterion_indices"])
        assert all(index in range(3) for index in review["regressed_criterion_indices"])
        assert all(
            1 <= i <= len(case["failure_checks"]) for i in review["failure_checks"]
        )
    for run in followup_runs:
        review = followup_reviews_by_run[run["run_id"]]
        case = cases[run["case_id"]]
        assert run["client_exit_code"] == 0 and run["answer"].strip()
        assert review["follow_up_run_id"] == run["run_id"]
        assert review["case_id"] == run["case_id"]
        previous = remediation_by_run[run["original_run_id"]]
        prior_review = remediation_review_by_run[previous["run_id"]]
        assert prior_review["case_id"] == run["case_id"]
        assert review["previous_remediation_run_id"] == previous["run_id"]
        assert review["previous_remediation_scores"] == prior_review["scores"]
        assert (
            hashlib.sha256(run["answer"].encode()).hexdigest() == run["answer_sha256"]
        )
        assert review["answer_sha256"] == run["answer_sha256"]
        assert len(review["scores"]) == len(case["expected"]) == 3
        assert all(score in (0, 1, 2) for score in review["scores"])
        assert all(
            1 <= i <= len(case["failure_checks"]) for i in review["failure_checks"]
        )
        assert run["source_commit"] == COMMIT
        verify_source_receipts(run["source_receipts"])
        assert (
            hashlib.sha256(
                remediation_harness.make_followup_prompt(previous).encode()
            ).hexdigest()
            == run["prompt_sha256"]
        )
        assert run["source_receipts"] == previous["source_receipts"]
        assert (
            run["evidence_receipt"]["sha256"]
            == hashlib.sha256(
                (ROOT / run["evidence_receipt"]["path"]).read_bytes()
            ).hexdigest()
        )
        for index, reason in enumerate(review["criterion_reasons"]):
            assert reason["index"] == index
            assert reason["criterion"] == case["expected"][index]
            assert reason["score"] == review["scores"][index]
    rem_total = sum(sum(r["scores"]) for r in remediation_reviews)
    follow_total = sum(sum(r["scores"]) for r in followup_reviews)
    replacing = sum(
        sum(remediation_reviews_by_case[r["case_id"]]["scores"]) for r in followup_runs
    )
    joined_total = rem_total - replacing + follow_total
    follow_cases = {r["case_id"] for r in followup_runs}
    final_reviews = dict(remediation_reviews_by_case)
    final_reviews.update(
        {r["case_id"]: followup_reviews_by_run[r["run_id"]] for r in followup_runs}
    )
    residual_after_followup = sum(
        bool(
            final_reviews[r["case_id"]]["residual_criterion_indices"]
            or final_reviews[r["case_id"]]["failure_checks"]
        )
        if r["case_id"] in follow_cases
        else bool(
            remediation_reviews_by_case[r["case_id"]]["residual_criterion_indices"]
            or remediation_reviews_by_case[r["case_id"]]["failure_checks"]
        )
        for r in remediation_reviews
    )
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
        "baseline_adjudicated_responses": len(baseline_adjudications),
        "new_63_baseline_adjudicated_marks": sum(
            sum(r["scores"]) for r in baseline_adjudications
        ),
        "second_model_responses": len(remediation_runs),
        "second_model_sum_of_marks": rem_total,
        "follow_up_responses": len(followup_runs),
        "follow_up_sum_of_marks": follow_total,
        "84_case_joined_sum_after_follow_up": joined_total,
        "84_case_responses_with_residual_criterion_or_flag_after_follow_up": residual_after_followup,
        "84_case_final_flagged_responses": sum(
            bool(r["failure_checks"]) for r in final_reviews.values()
        ),
        "84_case_final_flag_instances": sum(
            len(r["failure_checks"]) for r in final_reviews.values()
        ),
        "summary_sha256": hashlib.sha256(
            (ROOT / "evaluation/results-summary.md").read_bytes()
        ).hexdigest(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--record", action="store_true", help="rewrite the checked validation receipt"
    )
    args = parser.parse_args()
    receipt = check()
    receipt_path = ROOT / "validation/evaluation-trials.json"
    if args.record:
        receipt_path.write_text(json.dumps(receipt, indent=2) + "\n")
    else:
        assert json.loads(receipt_path.read_text()) == receipt, (
            "validation receipt is stale; rerun with --record after review"
        )
    print(json.dumps(receipt, indent=2))
