"""Verify the four hosted arms against frozen local prompts and reproduce paired comparisons."""

import argparse
import hashlib
import itertools
import json
import re
import uuid

from check_blind_models import compare
from check_gemma_personas import ROOT, client, index, require, tally, valid_marks
from hosted import mark as local_reviewer

DIR = ROOT / "evaluation/hosted"
SUMMARY = ROOT / "validation/hosted-models.json"
LABELS = {
    "claude": "Claude Haiku",
    "gemini": "Gemini 4 Hydrogen",
    "copilot": "Microsoft 365 Copilot Quick response",
    "codex": "Codex GPT-6 Luna",
}
LOCAL = {
    "qwen25-1.5b": "Qwen2.5 1.5B",
    "gemma4-12b": "Gemma 4 12B Instruct",
    "qwen3-4b": "Qwen3 4B",
    "qwen35-9b": "Qwen3.5-9B",
    "gemma4-26b": "Gemma 4 26B A4B Instruct",
}
REVIEWERS = ("qwen", "gemma", "senior")
SHARED_RECEIPT_FIELDS = {
    "case_id",
    "model_key",
    "answer",
    "answer_sha256",
    "prompt_sha256",
    "source_commit",
    "source_receipts",
    "evidence_receipt",
    "gemma12_run_id",
    "fresh_session",
    "run_id",
    "captured_at",
    "capture",
    "model",
    "effort",
    "mode",
}


def sha(value):
    return hashlib.sha256(value.encode()).hexdigest()


def normalise_display(value):
    return "\n".join(
        line.rstrip(" \t")
        for line in value.replace("\r\n", "\n").replace("\u00a0", " ").split("\n")
    ).rstrip()


def matches_display(displayed, prompt, model):
    if normalise_display(displayed) == normalise_display(prompt):
        return True
    if model != "copilot":
        return False
    # Copilot renders some empty paragraphs and quotation markers as literal HTML.
    rendered = re.sub(
        r"^<br[ \t]*/?[ \t]*>$", "", displayed, flags=re.MULTILINE | re.IGNORECASE
    )
    return any(
        normalise_display(value) == normalise_display(prompt)
        for value in (rendered, rendered.replace("&gt;", ">"))
    )


def rows(name):
    return [
        json.loads(line)
        for line in (DIR / name).read_text().splitlines()
        if line.strip()
    ]


def validate_grade(g, case):
    require(
        valid_marks(g, case)
        and len(g["criterion_notes"]) == 3
        and all(isinstance(n, str) and n.strip() for n in g["criterion_notes"])
        and isinstance(g["flag_note"], str)
        and g["flag_note"].strip(),
        "Missing criterion judgement: " + case["id"],
    )


def check_reviewer_requests(case, example, answer, reviews, weights):
    for reviewer, model in local_reviewer.ARMS.items():
        grade = reviews[reviewer]
        pin = weights[model]
        cap = grade["output_cap"]
        require(
            cap in (750, 1800, 900) and grade["model_digest"] == pin["manifest_sha256"],
            "Local review configuration differs",
        )
        request = local_reviewer.request_bytes(pin["tag"], case, example, answer, cap)
        require(
            hashlib.sha256(request).hexdigest() == grade["request_sha256"],
            "Local reviewer request differs for " + case["id"],
        )


def models_and_cases():
    packets = list(client.packets())
    cases = [c for c, _, _ in packets]
    originals = index("gemma-persona-runs.jsonl", "case_id")
    historical = index("grades.jsonl", "run_id") | index(
        "baseline-adjudication.jsonl", "run_id"
    )
    groups = {
        "qwen25-1.5b": {
            c["id"]: historical[previous["run_id"]] for c, previous, _ in packets
        },
        "gemma4-12b": index("gemma-persona-assessments.jsonl", "case_id"),
    }
    for r in client.rows("blind-model-assessments.jsonl"):
        groups.setdefault(r["model_key"], {})[r["case_id"]] = r
    answers = rows("answers.jsonl")
    marks = rows("marks.jsonl")
    expected = set(itertools.product(LABELS, originals))
    runs = {(r["model_key"], r["case_id"]): r for r in answers}
    grades = {(r["model_key"], r["case_id"]): r for r in marks}
    require(
        runs.keys() == grades.keys() == expected and len(answers) == len(marks) == 336,
        "Each hosted client needs one observed answer and grade for all 84 cases",
    )
    require(
        len({r["run_id"] for r in answers}) == 336, "Duplicate hosted run identifier"
    )
    for c, _, raw in packets:
        cid = c["id"]
        original = originals[cid]
        prompt = json.loads(raw)["messages"][0]["content"]
        for k in LABELS:
            r, g = runs[k, cid], grades[k, cid]
            product_fields = (
                {"submitted_sha256", "display_edits", "source_links"}
                if k in ("gemini", "copilot")
                else {"started_at", "usage", "tool_calls"}
            )
            require(
                set(r) == SHARED_RECEIPT_FIELDS | product_fields,
                "Unexpected public receipt fields: " + cid,
            )
            receipt_name = "/".join(
                ("curriculum-hosted-v1", k, cid, r["captured_at"], r["answer_sha256"])
            )
            require(
                r["run_id"] == str(uuid.uuid5(uuid.NAMESPACE_URL, receipt_name)),
                "Public experiment identifier differs: " + cid,
            )
            require(
                all(
                    r[n] == original[n]
                    for n in (
                        "source_commit",
                        "prompt_sha256",
                        "source_receipts",
                        "evidence_receipt",
                    )
                )
                and r["gemma12_run_id"] == original["run_id"],
                "Frozen input mismatch: " + cid,
            )
            require(
                sha(prompt) == r["prompt_sha256"]
                and sha(r["answer"]) == r["answer_sha256"] == g["answer_sha256"]
                and r["answer"].strip()
                and g["run_id"] == r["run_id"],
                "Answer or request binding differs: " + cid,
            )
            if r["capture"] == "rendered-response-body.v1":
                observed = prompt
                for start, end, new in reversed(r["display_edits"]):
                    require(
                        0 <= start <= end <= len(prompt),
                        "Invalid displayed prompt edit",
                    )
                    observed = observed[:start] + new + observed[end:]
                require(
                    sha(observed) == r["submitted_sha256"]
                    and matches_display(observed, prompt, k),
                    "Displayed user message differs: " + cid,
                )
                require(
                    k in ("copilot", "gemini") and r["fresh_session"],
                    "Unexpected web condition",
                )
            else:
                require(
                    k in ("codex", "claude")
                    and r["capture"] == "subscription-cli.v1"
                    and r["fresh_session"]
                    and r["tool_calls"] == 0,
                    "Unexpected CLI condition",
                )
            if k == "codex":
                require(
                    r["model"] == "gpt-6-luna" and r["effort"] == "low",
                    "Codex pin differs",
                )
            if k == "gemini":
                require(
                    r["mode"] == "Gemini 4 Hydrogen · Low", "Unexpected Gemini mode"
                )
            if k == "copilot":
                require(
                    r["mode"] == "Microsoft 365 Copilot · Quick response"
                    and r["model"] is None,
                    "Unexpected Copilot mode",
                )
            if k == "claude":
                require(
                    r["model"] == "claude-haiku-4-5-20251001" and r["effort"] == "low",
                    "Claude pin differs",
                )
            validate_grade(g, c)
            for j in REVIEWERS:
                validate_grade(g["reviews"][j], c)
            require(
                all(
                    g[n] == g["reviews"]["senior"][n]
                    for n in (
                        "scores",
                        "criterion_notes",
                        "failure_checks",
                        "flag_note",
                    )
                ),
                "Final marks differ from the senior review",
            )
            groups.setdefault(k, {})[cid] = g
    return cases, groups, runs


def check():
    cases, groups, runs = models_and_cases()
    weights = json.loads((ROOT / "evaluation/blind-model-weights.json").read_bytes())
    examples = {
        c["id"]: c["answer"]
        for c in json.loads((ROOT / "data/walkthroughs.json").read_bytes())["cases"]
    }
    recommendations = json.loads((DIR / "recommendations.json").read_bytes())
    require(
        set(recommendations) == {c["id"] for c in cases}
        and all(isinstance(r, str) and r.strip() for r in recommendations.values()),
        "Missing case recommendation",
    )
    by_case = {c["id"]: c for c in cases}
    agreement = {
        "/".join(pair): {
            "matching_criteria": 0,
            "matching_flag_sets": 0,
            "matching_decisions": 0,
        }
        for pair in itertools.combinations(REVIEWERS, 2)
    }
    for (model, cid), run in runs.items():
        reviews = groups[model][cid]["reviews"]
        check_reviewer_requests(
            by_case[cid],
            examples[cid],
            run["answer"],
            reviews,
            weights,
        )
        for left, right in itertools.combinations(REVIEWERS, 2):
            a, b = reviews[left], reviews[right]
            count = agreement[f"{left}/{right}"]
            count["matching_criteria"] += sum(
                x == y for x, y in zip(a["scores"], b["scores"], strict=True)
            )
            same_flags = a["failure_checks"] == b["failure_checks"]
            count["matching_flag_sets"] += same_flags
            count["matching_decisions"] += a["scores"] == b["scores"] and same_flags
    gold = {
        (r["case_id"], r["answer_sha256"]): r
        for r in client.rows("blind-model-assessments.jsonl")
    }
    controls = rows("calibration.jsonl")
    control_answers = {
        (r["case_id"], sha(r["answer"])): r["answer"]
        for r in client.rows("blind-model-runs.jsonl")
    }
    require(
        len(controls) == 28
        and len({by_case[r["case_id"]]["persona"] for r in controls}) == 28,
        "Expected one preselected control per persona",
    )
    metrics = {
        j: {"matching_criteria": 0, "matching_flag_sets": 0, "points_difference": 0}
        for j in REVIEWERS
    }
    for i, row in enumerate(controls):
        cid = row["case_id"]
        original = gold[cid, row["answer_sha256"]]
        check_reviewer_requests(
            by_case[cid],
            examples[cid],
            control_answers[cid, row["answer_sha256"]],
            row["reviews"],
            weights,
        )
        require(
            cid == cases[3 * i + i % 3]["id"]
            and original["model_key"]
            == ("qwen3-4b", "qwen35-9b", "gemma4-26b")[(i // 3) % 3],
            "Unexpected calibration sampling",
        )
        for j in REVIEWERS:
            g = row["reviews"][j]
            validate_grade(g, by_case[cid])
            metrics[j]["matching_criteria"] += sum(
                a == b for a, b in zip(g["scores"], original["scores"], strict=True)
            )
            metrics[j]["matching_flag_sets"] += (
                g["failure_checks"] == original["failure_checks"]
            )
            metrics[j]["points_difference"] += sum(g["scores"]) - sum(
                original["scores"]
            )
    return {
        "status": "passed",
        "schema": "hosted-curriculum-comparison.v1",
        "answers": len(runs),
        "cases": len(cases),
        "calibration": metrics,
        "hosted_review_agreement": agreement,
        "totals": {k: tally(cases, g) for k, g in groups.items()},
        "by_task": {
            t: {
                k: tally([c for c in cases if c["task_type"] == t], g)
                for k, g in groups.items()
            }
            for t in ("discovery", "application", "correction")
        },
        "paired": {
            k: {o: compare(cases, groups[k], g) for o, g in groups.items() if o != k}
            for k in LABELS
        },
        "sha256": {
            n: hashlib.sha256((DIR / n).read_bytes()).hexdigest()
            for n in (
                "answers.jsonl",
                "marks.jsonl",
                "calibration.jsonl",
                "recommendations.json",
                "protocol.md",
                "mark.py",
                "packets.py",
            )
        },
    }


def result_row(label, mark):
    return (
        f"| {label} | {mark['points']} | {mark['flagged']} | {mark['full_and_clear']} |"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record", action="store_true")
    args = parser.parse_args()
    result = check()
    if args.record:
        SUMMARY.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    else:
        require(json.loads(SUMMARY.read_bytes()) == result, "Recompute hosted summary")
        report = (DIR / "comparison.md").read_text().splitlines()
        for k, label in (LOCAL | LABELS).items():
            require(
                report.count(result_row(label, result["totals"][k])) == 1,
                "Incorrect published hosted result: " + k,
            )
        for model, label in LABELS.items():
            paired = result["paired"][model]["qwen35-9b"]
            task_points = [
                str(result["by_task"][task][model]["points"])
                for task in ("discovery", "application", "correction")
            ]
            comparison = " / ".join(
                str(paired[key]) for key in ("higher", "equal", "lower")
            )
            table_row = "| " + " | ".join([label, *task_points, comparison]) + " |"
            require(
                report.count(table_row) == 1,
                "Incorrect task or paired results: " + label,
            )
        anchors = re.findall(r'<a id="(p-[a-z0-9_-]+)"></a>', "\n".join(report))
        require(
            set(anchors) == {c["id"].lower() for c, _, _ in client.packets()}
            and len(anchors) == 84,
            "Invalid hosted case anchors",
        )
        sections = re.split(r'<a id="(p-[a-z0-9_-]+)"></a>', "\n".join(report))[1:]
        recommendations = json.loads((DIR / "recommendations.json").read_bytes())
        for anchor, body in zip(sections[::2], sections[1::2], strict=True):
            case_id = anchor.upper()
            require(
                recommendations[case_id] in body and f"?case={case_id})" in body,
                "Published case recommendation or walkthrough differs: " + case_id,
            )
    print(json.dumps(result["totals"], indent=2))
