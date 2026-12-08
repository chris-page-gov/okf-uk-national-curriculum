"""Replay all 84 Gemma inputs and verify the paired marks against the frozen rubric."""

import argparse
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "evaluation"))
import gemma_persona_client as client

TARGET = ROOT / "validation/gemma-personas.json"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def index(name, key):
    records = client.rows(name)
    lookup = {row[key]: row for row in records}
    require(len(lookup) == len(records), "Duplicate key in " + name)
    return lookup


def tally(cases, grades):
    total = weighted = possible = full = flagged = 0
    for case in cases:
        grade = grades[case["id"]]
        scores, weights = grade["scores"], case["weights"]
        total += sum(scores)
        weighted += sum(s * w for s, w in zip(scores, weights, strict=True))
        possible += 2 * sum(weights)
        flagged += bool(grade["failure_checks"])
        full += scores == [2, 2, 2] and not grade["failure_checks"]
    return {
        "answers": len(cases),
        "points": total,
        "possible": 6 * len(cases),
        "weighted": weighted,
        "weighted_possible": possible,
        "flagged": flagged,
        "full_and_clear": full,
    }


def valid_marks(mark, case):
    scores, flags = mark["scores"], mark["failure_checks"]
    return (
        len(scores) == 3
        and all(type(n) is int and 0 <= n <= 2 for n in scores)
        and flags == sorted(set(flags))
        and all(type(n) is int and 1 <= n <= len(case["failure_checks"]) for n in flags)
    )


def check():
    packets = list(client.packets())
    cases = [c for c, _, _ in packets]
    ids = {c["id"] for c in cases}
    runs = index("gemma-persona-runs.jsonl", "case_id")
    grades = index("gemma-persona-assessments.jsonl", "case_id")
    require(
        ids == runs.keys() == grades.keys(),
        "Gemma responses and assessments must cover the 84 distinct cases",
    )
    require(len({r["run_id"] for r in runs.values()}) == 84, "Duplicate Gemma run IDs")
    reasons = Counter()
    agreements = Counter()
    for case, previous, raw in packets:
        cid = case["id"]
        run, grade = runs[cid], grades[cid]
        require(
            all(
                run[k] == previous[k]
                for k in (
                    "prompt_sha256",
                    "source_commit",
                    "evidence_receipt",
                    "source_receipts",
                )
            )
            and run["original_run_id"] == previous["run_id"],
            "Broken source or baseline binding: " + cid,
        )
        result = run["result"]
        require(
            run["request_sha256"] == client.sha(raw)
            and run["manifest_sha256"] == client.DIGEST
            and result["done"] is True
            and result["model"] == client.TAG
            and run["runtime_version"] == "0.40.21"
            and result["done_reason"] in ("stop", "length")
            and result["eval_count"] > 0
            and result["prompt_eval_count"] > 0
            and isinstance(run["answer"], str),
            "Invalid inference receipt: " + cid,
        )
        reasons[result["done_reason"]] += 1
        require(
            grade["run_id"] == run["run_id"]
            and grade["answer_sha256"] == client.sha(run["answer"].encode()),
            "Grade belongs to another response: " + cid,
        )
        require(
            valid_marks(grade, case)
            and len(grade["criterion_notes"]) == 3
            and all(n.strip() for n in grade["criterion_notes"])
            and grade["recommendation"].strip(),
            "Invalid rubric or missing case feedback: " + cid,
        )
        if not run["answer"].strip():
            require(grade["scores"] == [0, 0, 0], "Empty answer awarded marks: " + cid)
        a, b = grade["reviewer_a"], grade["reviewer_b"]
        require(
            valid_marks(a, case) and valid_marks(b, case),
            "Invalid independent marks: " + cid,
        )
        agreements["criteria"] += sum(
            x == y for x, y in zip(a["scores"], b["scores"], strict=True)
        )
        agreements["flag_sets"] += a["failure_checks"] == b["failure_checks"]
        same = a["scores"] == b["scores"] and a["failure_checks"] == b["failure_checks"]
        agreements["complete_cases"] += same
        if same:
            require(
                all(grade[k] == a[k] for k in ("scores", "failure_checks")),
                "Agreed score changed: " + cid,
            )
        else:
            require(
                bool(grade.get("adjudication", "").strip()),
                "Missing adjudication: " + cid,
            )

    first = index("grades.jsonl", "run_id") | index(
        "baseline-adjudication.jsonl", "run_id"
    )
    baselines = {c["id"]: first[p["run_id"]] for c, p, _ in packets}
    qwen3 = index("remediation-assessments.jsonl", "case_id")
    followup = index("follow-up-assessments.jsonl", "case_id")
    groups = {
        "qwen2.5": baselines,
        "qwen3": qwen3,
        "qwen3_with_followups": qwen3 | followup,
        "gemma": grades,
    }
    paired = {}
    for name, group in groups.items():
        if name == "gemma":
            continue
        differences = [
            sum(grades[cid]["scores"]) - sum(group[cid]["scores"])
            for cid in sorted(ids)
        ]
        paired[name] = {
            "higher": sum(n > 0 for n in differences),
            "equal": differences.count(0),
            "lower": sum(n < 0 for n in differences),
            "point_difference": sum(differences),
        }
    by_task = {
        t: {
            name: tally([c for c in cases if c["task_type"] == t], g)
            for name, g in groups.items()
        }
        for t in sorted({c["task_type"] for c in cases})
    }
    return {
        "schema": "curriculum-persona-model-comparison.v1",
        "status": "passed",
        "source_revision": packets[0][1]["source_commit"],
        "baseline_revision": "b60112b84cb74157a13fb43baf745ea2d39e8231",
        "verified_prompts": len(cases),
        "personas": len({c["persona"] for c in cases}),
        "model": client.TAG,
        "model_manifest_sha256": client.DIGEST,
        "inference_options": client.OPTIONS,
        "completion_reasons": dict(reasons),
        "grader_agreement_before_adjudication": dict(agreements),
        "totals": {name: tally(cases, group) for name, group in groups.items()},
        "by_task": by_task,
        "paired_gemma_scores": paired,
        "sha256": {
            name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest()
            for name in (
                "evaluation/gemma-persona-runs.jsonl",
                "evaluation/gemma-persona-assessments.jsonl",
                "evaluation/persona-cases.json",
                "evaluation/gemma_persona_client.py",
            )
        },
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    summary = check()
    if args.record:
        TARGET.write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")
    else:
        require(
            json.loads(TARGET.read_bytes()) == summary,
            "Published Gemma persona summary differs",
        )
    print(json.dumps(summary["totals"], indent=2))
