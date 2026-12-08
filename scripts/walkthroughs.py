"""Build the question catalogue and compact directed edge index for the reader."""

import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path

from corpus import COMMIT, ROOT


def load(path, root=ROOT):
    return json.loads((root / path).read_bytes())


def encode(value):
    return (
        json.dumps(value, separators=(",", ":"), ensure_ascii=False) + "\n"
    ).encode()


def compressed(value):
    output = io.BytesIO()
    with gzip.GzipFile(filename="", mode="wb", fileobj=output, mtime=0) as stream:
        stream.write(encode(value))
    return output.getvalue()


def build(root):
    rows = load("data/search.json", root)
    indices = {row[0]: i for i, row in enumerate(rows)}
    predicates = sorted(load("data/predicates.json", root))
    relations = []
    for shard in sorted((root / "data/records").glob("*.json")):
        for slug, record in json.loads(shard.read_bytes()).items():
            for predicate, target in record["out"]:
                relations.append(
                    [indices[slug], predicates.index(predicate), indices[target]]
                )
    relations.sort()
    assert len(relations) == load("okf-explorer.json", root)["counts"]["relationships"]
    views = load("source/editorial/walkthroughs.json")
    cases = (
        load("evaluation/persona-cases.json")["cases"]
        + load("evaluation/cases.json")["cases"]
    )
    steps = load("source/editorial/worked-answers.json")
    milestones = load("source/editorial/timelines.json")
    assert set(steps) == {c["id"] for c in cases}
    catalogue = []
    for case in cases:
        cid = case["id"]
        prefix = cid.rsplit("-", 1)[0] if cid.startswith("P-") else cid
        specific = [v for v in views.values() if cid in v["cases"]]
        (view,) = specific or [v for v in views.values() if prefix in v["cases"]]
        anchor = indices[view["anchor"]]
        predicate = predicates.index(view["predicate"])
        assert any(p == predicate and anchor in (s, t) for s, p, t in relations)
        story, _, question = case["task"].partition("\n\nQuestion: ")
        catalogue.append(
            {
                "id": cid,
                "persona": case["persona"],
                "kind": case.get("task_type", "worked question"),
                "story": case.get("story", view["read"]),
                "question": question or story,
                "answer": steps[cid],
                "milestones": milestones[prefix.removeprefix("P-")],
                "title": view["title"],
                "anchor": view["anchor"],
                "predicate": view["predicate"],
                "read": view["read"],
                "sources": case["sources"],
                "weights": case["weights"],
                "criteria": case["expected"],
            }
        )
    edge_bytes = compressed({"predicates": predicates, "edges": relations})
    path = "data/walkthrough-edges.json.gz"
    guide = {
        "schema": "curriculum-walkthroughs.v1",
        "source_revision": COMMIT,
        "cases": catalogue,
        "edges": path,
        "sha256": hashlib.sha256(edge_bytes).hexdigest(),
        "search_sha256": hashlib.sha256(
            (root / "data/search.json").read_bytes()
        ).hexdigest(),
    }
    text = [
        "# Question index",
        "",
        "Each question has an interactive graph and a source-linked worked answer.",
        "",
    ]
    for c in catalogue:
        text.extend(
            [
                f"## {c['persona']} · {c['kind']} ({c['id']})",
                "",
                c["question"],
                "",
                c["answer"],
                "",
                (
                    f"[Walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case={c['id']}) · "
                    f"[Worked record](https://chris-page-gov.github.io/okf-uk-national-curriculum/?id={c['anchor']}) · "
                    f"[Pinned evidence](https://github.com/chris-page-gov/national-curriculum-dataset/blob/{COMMIT}/{c['sources'][0]})"
                ),
                "",
            ]
        )
    return {
        path: edge_bytes,
        "data/walkthroughs.json": encode(guide),
        "docs/questions.md": ("\n".join(text).rstrip() + "\n").encode(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--out", type=Path, default=ROOT)
    args = parser.parse_args()
    for name, payload in build(args.out).items():
        dest = args.out / name
        if args.check:
            if dest.read_bytes() != payload:
                raise SystemExit("Stale walkthrough projection: " + name)
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(payload)
    print("Verified question catalogue, focus relationships and complete edge index.")
