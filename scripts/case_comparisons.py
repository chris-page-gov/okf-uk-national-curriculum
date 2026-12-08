"""Publish the marked client answers alongside each role's source-linked walkthrough."""

import argparse
import json
import re
from pathlib import Path

from corpus import ROOT

EVALUATION = ROOT / "evaluation"
SITE = "https://chris-page-gov.github.io/okf-uk-national-curriculum/"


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


def section(title, answer, grade, case):
    run, run_ref = answer
    marks, mark_ref = grade
    assert run["case_id"] == marks["case_id"] == case["id"]
    scores = marks["scores"]
    weighted = sum(s * w for s, w in zip(scores, case["weights"], strict=True))
    flags = [case["failure_checks"][i - 1] for i in marks["failure_checks"]]
    out = [
        f"### {title}",
        "",
        quotation(run["answer"]),
        "",
        (
            f"The three criteria earned **{' + '.join(map(str, scores))} = {sum(scores)}/6**. "
            f"The weighted total is **{weighted}/{2 * sum(case['weights'])}**."
        ),
        "",
    ]
    if flags:
        out.extend(
            ["Critical checks flagged by the reviewer", ""]
            + ["- " + f for f in flags]
            + [""]
        )
    out.extend([f"[Observed answer]({run_ref}) · [Marking record]({mark_ref})", ""])
    return out


def render():
    cases = json.loads((EVALUATION / "persona-cases.json").read_bytes())["cases"]
    baseline = labelled_rows("runs.jsonl", "run_id")
    grades = labelled_rows("grades.jsonl", "run_id")
    grades.update(labelled_rows("baseline-adjudication.jsonl", "run_id"))
    repeated = labelled_rows("remediation-runs.jsonl", "case_id")
    reviews = labelled_rows("remediation-assessments.jsonl", "case_id")
    follow_ups = labelled_rows("follow-up-runs.jsonl", "case_id")
    follow_up_reviews = labelled_rows("follow-up-assessments.jsonl", "case_id")
    if set(follow_ups) != set(follow_up_reviews) or not set(follow_ups) <= set(
        repeated
    ):
        raise ValueError("Each follow-up must match a marked role task")
    if set(repeated) != {c["id"] for c in cases} or set(reviews) != set(repeated):
        raise ValueError(
            "The paired comparison requires both clients for every role task"
        )
    lines = [
        "# Marked answers by question",
        "",
        (
            "Each of the 84 role questions has a walkthrough, two observed answers and the author's marks. "
            "The Qwen3 client received the first answer and revised evidence instructions. "
            "Marks describe these recorded attempts. Each of three criteria earns 0, 1 or 2 points. "
            "The weighted total uses the individual case's published weights. Selected cases include a further run with revised evidence. "
            "[Evaluation method and results](results-summary.md)"
        ),
        "",
    ]
    for case in cases:
        cid = case["id"]
        second = repeated[cid]
        original_id = second[0]["original_run_id"]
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
            ]
        )
        lines.extend(
            f"{i}. {criterion}" for i, criterion in enumerate(case["expected"], 1)
        )
        lines.append("")
        lines.extend(
            section(
                "First answer · Qwen2.5 1.5B",
                baseline[original_id],
                grades[original_id],
                case,
            )
        )
        lines.extend(section("Second answer · Qwen3 4B", second, reviews[cid], case))
        if cid in follow_ups:
            lines.extend(
                section(
                    "Targeted follow-up · Qwen3 4B",
                    follow_ups[cid],
                    follow_up_reviews[cid],
                    case,
                )
            )
    return "\n".join(lines)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--out", type=Path, default=ROOT, help="Output repository root")
    args = parser.parse_args()
    target = args.out / "evaluation/case-comparisons.md"
    content = render()
    if args.check:
        if target.read_text() != content:
            raise SystemExit("Regenerate the marked case comparisons")
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content)
