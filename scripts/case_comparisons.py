"""Publish marked client answers and recommendations for each role walkthrough."""

import argparse
import json
import re
from pathlib import Path

from corpus import COMMIT, ROOT

EVALUATION = ROOT / "evaluation"
SITE = "https://chris-page-gov.github.io/okf-uk-national-curriculum/"
UPSTREAM = (
    f"https://github.com/chris-page-gov/national-curriculum-dataset/blob/{COMMIT}/"
)


def labelled_rows(filename, key):
    rows = {}
    for line, text in enumerate((EVALUATION / filename).read_text().splitlines(), 1):
        item = json.loads(text)
        ident = item[key]
        if ident in rows:
            raise ValueError(f"Duplicate {key} in {filename}: {ident}")
        rows[ident] = (item, f"{filename}#L{line}")
    return rows


def quotation(answer):
    # Keep model output inert on GitHub, including Markdown links and HTML.
    plain = re.sub(r"([\\`*_{}\[\]()#+!|<>~\-])", r"\\\1", answer.strip())
    return "\n".join(("> " + line).rstrip() for line in plain.splitlines())


def attempt(title, answer, grade, case, grade_run_key):
    run, run_ref = answer
    marks, mark_ref = grade
    if (
        run["case_id"] != case["id"]
        or marks["case_id"] != case["id"]
        or run["run_id"] != marks[grade_run_key]
    ):
        raise ValueError(f"Mismatched answer and marks for {case['id']}: {title}")
    scores = marks["scores"]
    if len(scores) != len(case["expected"]) or any(
        type(s) is not int or s not in (0, 1, 2) for s in scores
    ):
        raise ValueError(f"Invalid scores for {case['id']}: {title}")
    flags = marks["failure_checks"]
    if any(
        type(i) is not int or not 1 <= i <= len(case["failure_checks"]) for i in flags
    ):
        raise ValueError(f"Invalid critical check for {case['id']}: {title}")
    return {
        "title": title,
        "answer": run["answer"],
        "scores": scores,
        "weighted": sum(s * w for s, w in zip(scores, case["weights"], strict=True)),
        "flags": [case["failure_checks"][i - 1] for i in flags],
        "run": run_ref,
        "marks": mark_ref,
    }


def comparison_data(cases):
    baseline = labelled_rows("runs.jsonl", "run_id")
    grades = labelled_rows("grades.jsonl", "run_id")
    grades.update(labelled_rows("baseline-adjudication.jsonl", "run_id"))
    repeated = labelled_rows("remediation-runs.jsonl", "case_id")
    reviews = labelled_rows("remediation-assessments.jsonl", "case_id")
    follow_ups = labelled_rows("follow-up-runs.jsonl", "case_id")
    follow_up_reviews = labelled_rows("follow-up-assessments.jsonl", "case_id")
    gemma = labelled_rows("gemma-persona-runs.jsonl", "case_id")
    gemma_reviews = labelled_rows("gemma-persona-assessments.jsonl", "case_id")
    expected = {c["id"] for c in cases}
    if any(set(rows) != expected for rows in (repeated, reviews, gemma, gemma_reviews)):
        raise ValueError("Each role task requires a marked Qwen3 and Gemma answer")
    if set(follow_ups) != set(follow_up_reviews) or not set(follow_ups) <= expected:
        raise ValueError("Each follow-up must match a marked role task")
    result = {}
    for case in cases:
        cid = case["id"]
        original_id = repeated[cid][0]["original_run_id"]
        items = [
            attempt(
                "First answer · Qwen2.5 1.5B",
                baseline[original_id],
                grades[original_id],
                case,
                "run_id",
            ),
            attempt(
                "Second answer · Qwen3 4B",
                repeated[cid],
                reviews[cid],
                case,
                "remediation_run_id",
            ),
            attempt(
                "Gemma 4 12B Instruct", gemma[cid], gemma_reviews[cid], case, "run_id"
            ),
        ]
        if cid in follow_ups:
            items.append(
                attempt(
                    "Targeted follow-up · Qwen3 4B",
                    follow_ups[cid],
                    follow_up_reviews[cid],
                    case,
                    "follow_up_run_id",
                )
            )
        mark, mark_ref = gemma_reviews[cid]
        notes = mark["criterion_notes"]
        if len(notes) != len(case["expected"]) or any(
            not isinstance(n, str) or not n.strip() for n in notes
        ):
            raise ValueError(f"Missing Gemma criterion notes for {cid}")
        if (
            not isinstance(mark["recommendation"], str)
            or not mark["recommendation"].strip()
        ):
            raise ValueError(f"Missing recommendation for {cid}")
        result[cid] = {
            "attempts": items,
            "criterion_notes": notes,
            "recommendation": mark["recommendation"],
            "recommendation_record": mark_ref,
        }
    return result


def section(item, maximum):
    scores = item["scores"]
    lines = [
        f"### {item['title']}",
        "",
        quotation(item["answer"]),
        "",
        (
            f"The three criteria earned **{' + '.join(map(str, scores))} = {sum(scores)}/6**. "
            f"The weighted total is **{item['weighted']}/{maximum}**."
        ),
        "",
    ]
    if item["flags"]:
        lines.extend(
            ["Critical checks flagged by the reviewer", ""]
            + ["- " + flag for flag in item["flags"]]
            + [""]
        )
    else:
        lines.extend(["The reviewer flagged no critical checks.", ""])
    lines.extend(
        [f"[Observed answer]({item['run']}) · [Marking record]({item['marks']})", ""]
    )
    return lines


def outputs():
    cases = json.loads((EVALUATION / "persona-cases.json").read_bytes())["cases"]
    data = comparison_data(cases)
    lines = [
        "# Marked answers by question",
        "",
        (
            "Each role question has recorded answers from Qwen2.5, Qwen3 and Gemma and an editorial recommendation. "
            "Each criterion earns 0, 1 or 2 points before weighting. Qwen3 received the first answer and revised evidence instructions. "
            "Selected questions also have a separately marked Qwen3 follow-up. [Evaluation method and results](results-summary.md)"
        ),
        "",
    ]
    for case in cases:
        cid = case["id"]
        review = data[cid]
        lines.extend(
            [
                f'<a id="{cid.lower()}"></a>',
                "",
                f"## {case['persona']} · {case['task_type']}",
                "",
                case["task"].partition("\n\nQuestion: ")[2],
                "",
                f"[Open the walkthrough, timeline and graph]({SITE}walkthroughs.html?case={cid})",
                "",
                "### Reviewer recommendation",
                "",
                review["recommendation"],
                "",
                f"[Recommendation and marking record]({review['recommendation_record']}) · "
                + " · ".join(
                    f"[Source {i}]({UPSTREAM}{src})"
                    for i, src in enumerate(case["sources"], 1)
                ),
                "",
                "### Marking criteria",
                "",
            ]
        )
        for criterion, weight, note in zip(
            case["expected"], case["weights"], review["criterion_notes"], strict=True
        ):
            lines.append(f"- {criterion} (weight {weight}). Gemma assessment: {note}")
        lines.append("")
        for item in review["attempts"]:
            lines.extend(section(item, 2 * sum(case["weights"])))
    return {
        "evaluation/case-comparisons.md": "\n".join(lines),
        "data/walkthrough-comparisons.json": json.dumps(
            data, ensure_ascii=False, separators=(",", ":")
        )
        + "\n",
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--out", type=Path, default=ROOT, help="Output repository root")
    args = parser.parse_args()
    for filename, content in outputs().items():
        target = args.out / filename
        if args.check:
            if not target.is_file() or target.read_text() != content:
                raise SystemExit(f"Regenerate {filename}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(content)
