"""Publish marked client answers and recommendations for each role walkthrough."""

import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlsplit

from corpus import COMMIT, ROOT

EVALUATION = ROOT / "evaluation"
SITE = "https://chris-page-gov.github.io/okf-uk-national-curriculum/"
UPSTREAM = (
    f"https://github.com/chris-page-gov/national-curriculum-dataset/blob/{COMMIT}/"
)
BLIND_MODELS = {
    "qwen3-4b": "Qwen3 4B",
    "qwen35-9b": "Qwen3.5-9B",
    "gemma4-26b": "Gemma 4 26B A4B Instruct",
}
BLIND_RUNS = "blind-model-runs.jsonl"
BLIND_GRADES = "blind-model-assessments.jsonl"
BLIND_RECOMMENDATIONS = "blind-model-recommendations.json"
HOSTED_MODELS = {
    "claude": "Claude",
    "gemini": "Gemini",
    "copilot": "Copilot",
    "codex": "Codex",
}
HOSTED_RUNS = "hosted/answers.jsonl"
HOSTED_GRADES = "hosted/marks.jsonl"
HOSTED_RECOMMENDATIONS = "hosted/recommendations.json"


def labelled_rows(filename, *keys):
    rows = {}
    for line, text in enumerate((EVALUATION / filename).read_text().splitlines(), 1):
        item = json.loads(text)
        ident = tuple(item[key] for key in keys) if len(keys) > 1 else item[keys[0]]
        if ident in rows:
            raise ValueError(f"Duplicate key {keys} in {filename}: {ident}")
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


def assessment_notes(mark, case, title):
    notes = mark["criterion_notes"]
    if (
        not isinstance(notes, list)
        or len(notes) != len(case["expected"])
        or any(not isinstance(note, str) or not note.strip() for note in notes)
    ):
        raise ValueError(f"Missing {title} criterion notes for {case['id']}")
    recommendation = mark["recommendation"]
    if not isinstance(recommendation, str) or not recommendation.strip():
        raise ValueError(f"Missing {title} recommendation for {case['id']}")
    return notes, recommendation


def rendered_source_links(run):
    links = run.get("source_links", [])
    if not isinstance(links, list):
        raise TypeError(f"Invalid rendered source links for {run['run_id']}")
    for link in links:
        label, url = link["label"], link["url"]
        destination = urlsplit(url)
        if (
            not label.strip()
            or any(not char.isprintable() for char in label)
            or destination.scheme != "https"
            or not destination.hostname
            or destination.username is not None
            or any(
                char in "<>\\\"'" or char.isspace() or not char.isprintable()
                for char in url
            )
        ):
            raise ValueError(f"Invalid rendered source link for {run['run_id']}")
    return links


def first_answer_comparisons(cases, key, label, models, inputs, *, optional=False):
    present = [name for name in inputs if (EVALUATION / name).is_file()]
    if optional and not present:
        return {}
    if len(present) != len(inputs):
        raise ValueError(f"Incomplete {key} comparison inputs: {present}")
    runs_file, grades_file, recommendations_file = inputs
    runs = labelled_rows(runs_file, "model_key", "case_id")
    grades = labelled_rows(grades_file, "model_key", "case_id")
    recommendations = json.loads((EVALUATION / recommendations_file).read_text())
    expected = {(model, case["id"]) for model in models for case in cases}
    if set(runs) != expected or set(grades) != expected:
        raise ValueError(
            f"Each {key} first-answer client requires a marked run for every role task"
        )
    if len({run["run_id"] for run, _ in runs.values()}) != len(runs):
        raise ValueError(f"{label}s require unique run identifiers")
    if set(recommendations) != {case["id"] for case in cases} or any(
        not isinstance(note, str) or not note.strip()
        for note in recommendations.values()
    ):
        raise ValueError(f"Every role task requires a {key} comparison recommendation")
    result = {}
    for case in cases:
        cid = case["id"]
        attempts = []
        for model, name in models.items():
            pair = (model, cid)
            display_name = name
            if key == "hosted":
                display_name = runs[pair][0]["mode"]
                if not isinstance(display_name, str) or not display_name.strip():
                    raise ValueError(f"Missing {name} client mode for {cid}")
            title = f"{label} · {display_name}"
            item = attempt(title, runs[pair], grades[pair], case, "run_id")
            notes, recommendation = assessment_notes(grades[pair][0], case, name)
            item.update(
                model_key=model,
                criterion_notes=notes,
                recommendation=recommendation,
            )
            if key == "hosted" and (links := rendered_source_links(runs[pair][0])):
                item["source_links"] = links
            attempts.append(item)
        result[cid] = {
            f"{key}_attempts": attempts,
            f"{key}_recommendation": recommendations[cid],
            f"{key}_recommendation_record": recommendations_file,
        }
    return result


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
    blind_reviews = first_answer_comparisons(
        cases,
        "blind",
        "Blind first answer",
        BLIND_MODELS,
        (BLIND_RUNS, BLIND_GRADES, BLIND_RECOMMENDATIONS),
    )
    hosted_reviews = first_answer_comparisons(
        cases,
        "hosted",
        "Hosted first answer",
        HOSTED_MODELS,
        (HOSTED_RUNS, HOSTED_GRADES, HOSTED_RECOMMENDATIONS),
        optional=True,
    )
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
        notes, recommendation = assessment_notes(mark, case, "Gemma")
        result[cid] = {
            "attempts": items,
            "criterion_notes": notes,
            "recommendation": recommendation,
            "recommendation_record": mark_ref,
            **blind_reviews.get(cid, {}),
            **hosted_reviews.get(cid, {}),
        }
    return result


def section(item, maximum, heading="###"):
    scores = item["scores"]
    lines = [
        f"{heading} {item['title']}",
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
    if "criterion_notes" in item:
        lines.extend(
            ["Criterion notes", ""]
            + [f"{i}. {note}" for i, note in enumerate(item["criterion_notes"], 1)]
            + ["", item["recommendation"], ""]
        )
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
            "Each role question has recorded answers and an editorial recommendation. "
            "Each criterion earns 0, 1 or 2 points before weighting. In a separate revision trial Qwen3 4B received the earlier answer and revised evidence instructions. "
            "Selected questions also have a separately marked Qwen3 follow-up. [Evaluation method and results](results-summary.md)"
        ),
        "",
    ]
    if any("blind_attempts" in review for review in data.values()):
        lines.extend(
            [
                "The blind comparison records three independent first answers to each question, with no prior answer or marking material. The historical trials follow the blind answers for each question.",
                "[Blind first-answer method and results](blind-model-comparison.md)",
                "",
            ]
        )
    if any("hosted_attempts" in review for review in data.values()):
        lines.extend(
            [
                "The hosted comparison covers four clients. Their answers, marks and recommendations are available from each question walkthrough.",
                "[Hosted comparison method and results](hosted/comparison.md)",
                "",
            ]
        )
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
            ]
        )
        if "hosted_attempts" in review:
            lines.extend(
                [
                    (
                        f"[Open hosted answers and marks]({SITE}walkthroughs.html?case={cid}#hosted-review) · "
                        f"[Read this question in the hosted comparison](hosted/comparison.md#{cid.lower()})"
                    ),
                    "",
                ]
            )
            for item in review["hosted_attempts"]:
                for link in item.get("source_links", []):
                    label = re.sub(r"([\\\[\]<>`*_!])", r"\\\1", link["label"])
                    lines.extend(
                        [f"- {item['title']} · [{label}](<{link['url']}>)", ""]
                    )
        if "blind_attempts" in review:
            lines.extend(
                [
                    "### Editorial recommendation",
                    "",
                    review["blind_recommendation"],
                    "",
                    f"[Editorial recommendation records]({review['blind_recommendation_record']})",
                    "",
                    "### Blind first answers",
                    "",
                ]
            )
            for item in review["blind_attempts"]:
                lines.extend(section(item, 2 * sum(case["weights"]), "####"))
            lines.extend(["### Historical trials", ""])
        historical_heading = "####" if "blind_attempts" in review else "###"
        lines.extend(
            [
                f"{historical_heading} Reviewer recommendation",
                "",
                review["recommendation"],
                "",
                f"[Recommendation and marking record]({review['recommendation_record']}) · "
                + " · ".join(
                    f"[Source {i}]({UPSTREAM}{src})"
                    for i, src in enumerate(case["sources"], 1)
                ),
                "",
                f"{historical_heading} Marking criteria",
                "",
            ]
        )
        for criterion, weight, note in zip(
            case["expected"], case["weights"], review["criterion_notes"], strict=True
        ):
            lines.append(f"- {criterion} (weight {weight}). Gemma assessment: {note}")
        lines.append("")
        for item in review["attempts"]:
            lines.extend(section(item, 2 * sum(case["weights"]), historical_heading))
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
