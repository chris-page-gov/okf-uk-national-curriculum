"""Verify frozen inputs, independent rubric marks and paired model comparisons."""

import argparse
import itertools
import json
import statistics
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "evaluation"))
import blind_model_client as client
from check_gemma_personas import ROOT, index, require, tally, valid_marks

EVALUATION = ROOT / "evaluation"
TARGET = ROOT / "validation/blind-models.json"
LABELS = {
    "qwen25-1.5b": "Qwen2.5 1.5B",
    "gemma4-12b": "Gemma 4 12B Instruct",
    "qwen3-4b": "Qwen3 4B",
    "qwen35-9b": "Qwen3.5-9B",
    "gemma4-26b": "Gemma 4 26B A4B Instruct",
    "qwen3-4b-revision": "Qwen3 4B with an earlier answer",
    "qwen3-4b-targeted-substitutions": "Qwen3 with 22 follow-ups substituted",
}


def records(name):
    rows = client.baseline.rows(name)
    result = {(r["model_key"], r["case_id"]): r for r in rows}
    require(len(rows) == len(result) == 252, "Expected 252 distinct rows in " + name)
    return result


def compare(cases, left, right):
    differences = [
        sum(left[c["id"]]["scores"]) - sum(right[c["id"]]["scores"]) for c in cases
    ]
    return {
        "higher": sum(n > 0 for n in differences),
        "equal": differences.count(0),
        "lower": sum(n < 0 for n in differences),
        "point_difference": sum(differences),
    }


def check():
    raw = records("blind-model-runs.jsonl")
    grades = records("blind-model-assessments.jsonl")
    recommendations = json.loads(
        (EVALUATION / "blind-model-recommendations.json").read_bytes()
    )
    cases = [case for case, _, _ in client.baseline.packets()]
    ids = {c["id"] for c in cases}
    wanted = set(itertools.product(client.MODELS, ids))
    require(raw.keys() == grades.keys() == wanted, "Incomplete comparison")
    require(
        set(recommendations) == ids
        and all(isinstance(s, str) and s.strip() for s in recommendations.values()),
        "Missing recommendation",
    )
    require(len({r["run_id"] for r in raw.values()}) == 252, "Duplicate run ID")
    historical = index("grades.jsonl", "run_id") | index(
        "baseline-adjudication.jsonl", "run_id"
    )
    groups = {
        "qwen25-1.5b": {
            case["id"]: historical[previous["run_id"]]
            for case, previous, _ in client.baseline.packets()
        },
        "gemma4-12b": index("gemma-persona-assessments.jsonl", "case_id"),
    }
    weights = json.loads((EVALUATION / "blind-model-weights.json").read_bytes())
    require(weights.keys() == client.MODELS.keys(), "Missing model weight receipt")
    runtime, agreement = {}, {}
    for key, (tag, expected_digest) in client.MODELS.items():
        witness = weights[key]
        manifest_bytes = json.dumps(
            witness["manifest"], ensure_ascii=False, separators=(",", ":")
        ).encode()
        if key == "qwen3-4b":
            manifest_bytes += b"\n"
        layers = witness["manifest"]["layers"]
        require(
            witness["tag"] == tag
            and witness["manifest_sha256"] == expected_digest
            and client.baseline.sha(manifest_bytes) == expected_digest
            and witness["verified_blobs"] == 1 + len(layers)
            and witness["quantisation"] == "Q4_K_M",
            "Model identity differs: " + key,
        )
        if key == "qwen3-4b":
            require(
                any(
                    layer["digest"]
                    == "sha256:7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5"
                    for layer in layers
                ),
                "Qwen3 weights differ from the historical revision trial",
            )
        groups[key] = {cid: grades[key, cid] for cid in ids}
        matches = Counter()
        reasons = Counter()
        elapsed = []
        for case, original, body, digest in client.packets(key):
            cid = case["id"]
            r, g = raw[key, cid], grades[key, cid]
            label = f"{key} {cid}"
            res = r["result"]
            require(
                r["request_sha256"] == client.baseline.sha(body)
                and r["gemma12_run_id"] == original["run_id"]
                and all(
                    r[k] == original[k]
                    for k in (
                        "prompt_sha256",
                        "source_commit",
                        "evidence_receipt",
                        "source_receipts",
                    )
                )
                and r["manifest_sha256"] == digest
                and r["runtime_version"] == "0.40.21",
                "Mismatched input: " + label,
            )
            require(
                res["done"] is True
                and res["model"] == tag
                and res["done_reason"] in ("length", "stop")
                and res["prompt_eval_count"] > 0
                and res["eval_count"] > 0
                and res["total_duration"] > 0
                and isinstance(r["answer"], str),
                "Incomplete model receipt: " + label,
            )
            require(
                g["run_id"] == r["run_id"]
                and g["answer_sha256"] == client.baseline.sha(r["answer"].encode()),
                "Mismatched answer: " + label,
            )
            require(
                valid_marks(g, case)
                and len(g["criterion_notes"]) == 3
                and all(g["criterion_notes"])
                and g["recommendation"].strip(),
                "Missing marking evidence: " + label,
            )
            if not r["answer"].strip():
                require(
                    g["scores"] == [0, 0, 0], "Empty answer awarded marks: " + label
                )
            a, b = g["reviewer_a"], g["reviewer_b"]
            require(
                valid_marks(a, case) and valid_marks(b, case),
                "Invalid independent score: " + label,
            )
            matches["criteria"] += sum(
                x == y for x, y in zip(a["scores"], b["scores"], strict=True)
            )
            matches["flag_sets"] += a["failure_checks"] == b["failure_checks"]
            same = all(a[k] == b[k] for k in ("scores", "failure_checks"))
            matches["complete_cases"] += same
            if same:
                require(
                    all(g[k] == a[k] for k in ("scores", "failure_checks")),
                    "Agreed mark changed: " + label,
                )
            else:
                require(
                    bool(g.get("adjudication", "").strip()),
                    "Unresolved marking difference: " + label,
                )
            reasons[res["done_reason"]] += 1
            elapsed.append(res["total_duration"])
        agreement[key] = dict(matches)
        runtime[key] = {
            "model": tag,
            "manifest_sha256": digest,
            "completion_reasons": dict(reasons),
            "median_seconds": round(statistics.median(elapsed) / 1e9, 3),
            "total_seconds": round(sum(elapsed) / 1e9, 3),
        }
    first_keys = list(groups)
    qwen3_revised = index("remediation-assessments.jsonl", "case_id")
    groups["qwen3-4b-revision"] = qwen3_revised
    groups["qwen3-4b-targeted-substitutions"] = qwen3_revised | index(
        "follow-up-assessments.jsonl", "case_id"
    )
    return {
        "schema": "curriculum-blind-model-comparison.v1",
        "status": "passed",
        "cases": len(cases),
        "personas": len({c["persona"] for c in cases}),
        "source_revision": next(iter(raw.values()))["source_commit"],
        "matched_runs": len(raw),
        "runtime": runtime,
        "agreement_before_adjudication": agreement,
        "totals": {k: tally(cases, v) for k, v in groups.items()},
        "tasks": {
            t: {
                k: tally([c for c in cases if c["task_type"] == t], v)
                for k, v in groups.items()
            }
            for t in ("discovery", "application", "correction")
        },
        "paired_first_answers": {
            k: {j: compare(cases, groups[k], groups[j]) for j in first_keys if j != k}
            for k in client.MODELS
        },
        "blind_qwen3_versus_its_historical_revision": compare(
            cases, groups["qwen3-4b"], qwen3_revised
        ),
        "sha256": {
            p: client.baseline.sha((EVALUATION / p).read_bytes())
            for p in (
                "blind-model-runs.jsonl",
                "blind-model-assessments.jsonl",
                "blind-model-weights.json",
                "blind-model-recommendations.json",
                "blind_model_client.py",
                "persona-cases.json",
            )
        },
    }


def check_report(summary):
    """Keep published comparison tables in step with the answer-level receipts."""
    lines = (EVALUATION / "blind-model-comparison.md").read_text().splitlines()
    for key, label in LABELS.items():
        mark = summary["totals"][key]
        row = f"| {label} | {mark['points']} | {mark['flagged']} | {mark['full_and_clear']} |"
        require(lines.count(row) == 1, "Incorrect report total: " + label)
    for key in client.MODELS:
        points = [
            str(summary["tasks"][task][key]["points"])
            for task in ("discovery", "application", "correction")
        ]
        pair = summary["paired_first_answers"][key]["gemma4-12b"]
        values = " / ".join(str(pair[field]) for field in ("higher", "equal", "lower"))
        row = "| " + " | ".join([LABELS[key], *points, values]) + " |"
        require(lines.count(row) == 1, "Incorrect task comparison: " + LABELS[key])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    summary = check()
    if args.record:
        TARGET.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n")
    else:
        require(
            json.loads(TARGET.read_bytes()) == summary, "Comparison summary is stale"
        )
    if not args.record:
        check_report(summary)
    print(json.dumps(summary["totals"], indent=2))
