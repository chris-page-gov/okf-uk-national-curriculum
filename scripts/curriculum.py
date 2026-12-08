"""Search, read and traverse the published edition with per-file integrity checks."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import sys
from collections import deque
from functools import cached_property, lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class Reader:
    def __init__(self, root=ROOT):
        self.root = root
        self.manifest = json.loads((root / "data/manifest.json").read_bytes())
        self.load = lru_cache(maxsize=24)(self._load)
        self.rows = self.load("data/search.json")
        self.by_key = {row[0]: row for row in self.rows}
        if len(self.by_key) != len(self.rows):
            raise ValueError("Duplicate curriculum identifier")
        self.predicates = self.load("data/predicates.json")

    def _load(self, path):
        expected = self.manifest["sha256"][path]
        data = (self.root / path).read_bytes()
        if hashlib.sha256(data).hexdigest() != expected:
            raise ValueError(f"Checksum mismatch: {path}")
        return json.loads(gzip.decompress(data) if path.endswith(".gz") else data)

    @cached_property
    def _walkthroughs(self):
        name = "data/walkthroughs.json"
        expected = json.loads(
            (self.root / "validation/digests/data-plane.json").read_bytes()
        )[name]
        payload = (self.root / name).read_bytes()
        if hashlib.sha256(payload).hexdigest() != expected:
            raise ValueError("Checksum mismatch for the walkthrough catalogue")
        doc = json.loads(payload)
        if doc["source_revision"] != self.manifest["source_revision"]:
            raise ValueError("Walkthrough and graph source editions differ")
        return {case["id"]: case for case in doc["cases"]}

    def list_walkthroughs(self, persona="", kind=""):
        return {
            "cases": [
                {key: case[key] for key in ("id", "persona", "kind", "question")}
                for case in self._walkthroughs.values()
                if (not persona or persona.casefold() in case["persona"].casefold())
                and (not kind or kind == case["kind"])
            ]
        }

    def walkthrough(self, case_id):
        case = self._walkthroughs.get(case_id)
        if not case:
            raise ValueError("Unknown walkthrough case")
        revision = self.manifest["source_revision"]
        source_base = f"https://github.com/chris-page-gov/national-curriculum-dataset/blob/{revision}/"
        anchor = self.read(case["anchor"])
        return {
            "case_id": case_id,
            "question": case["question"],
            "worked_answer": case["answer"],
            "story": case["story"],
            "task_milestones": case["milestones"],
            "graph_reading": case["read"],
            "paired_client_evaluation": (
                "https://github.com/chris-page-gov/okf-uk-national-curriculum/"
                "blob/main/evaluation/case-comparisons.md#" + case_id.lower()
                if case_id.startswith("P-")
                else None
            ),
            "authority": "Independent editorial worked answer",
            "edition": "Draft national curriculum for England, proposed for first teaching in 2028",
            "source_revision": revision,
            "sources": [source_base + p for p in case["sources"]],
            "graph_record": case["anchor"],
            "graph_citations": anchor["source"],
            "predicate": case["predicate"],
            "walkthrough": "https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case="
            + case_id,
        }

    def search(self, query="", subject="", stage="", kind="", limit=12):
        terms = query.casefold().split()
        result = []
        for row in self.rows:
            slug, title, primary, facets, _shard, *extra = row
            if subject and subject not in facets.get("subject", []):
                continue
            if stage and stage not in facets.get("stage", []):
                continue
            if kind and kind not in (extra[1] if len(extra) > 1 else [primary]):
                continue
            text = " ".join(
                [slug, title, primary, *(facets.get("subject", [])), str(extra[:1])]
            ).casefold()
            if all(t in text for t in terms):
                result.append(
                    {"id": slug, "title": title, "type": primary, "facets": facets}
                )
        return {
            "matched": len(result),
            "records": result[: max(1, min(100, limit))],
            "source_revision": self.manifest["source_revision"],
        }

    def read(self, slug):
        if slug not in self.by_key:
            raise ValueError("Unknown curriculum identifier")
        shard = self.by_key[slug][4]
        return self.load(f"data/records/{shard}.json")[slug]

    def assertion(self, start, pred, end):
        triple = [
            self.read(start)["iri"],
            self.predicates[pred]["iri"],
            self.read(end)["iri"],
        ]
        sha = hashlib.sha256(
            (
                json.dumps(triple, ensure_ascii=False, separators=(",", ":")) + "\n"
            ).encode()
        ).hexdigest()
        part = self.by_key[start][4]
        graph = self.load(f"data/linked/{part}.jsonld.gz")["@graph"]
        assertion = next(n for n in graph if n["@id"].endswith("/assertion/" + sha))
        return assertion

    def evidence(self, slug, direction="out", predicate="", offset=0, limit=12):
        if direction not in ("in", "out") or offset < 0:
            raise ValueError("Use in or out and a non-negative offset")
        record = self.read(slug)
        pairs = [
            pair for pair in record[direction] if not predicate or pair[0] == predicate
        ]
        links = []
        for pred, target in pairs[offset : offset + max(1, min(100, limit))]:
            start, end = (slug, target) if direction == "out" else (target, slug)
            assertion = self.assertion(start, pred, end)
            links.append(
                {
                    "record": target,
                    "title": self.by_key[target][1],
                    "assertion": assertion,
                }
            )
        return {
            "source_revision": self.manifest["source_revision"],
            "id": slug,
            "direction": direction,
            "total": len(pairs),
            "offset": offset,
            "links": links,
        }

    def trail(self, start, target, max_steps=4):
        """Find a short citation-bearing path. Hubs such as rdf:type cannot create shortcuts."""
        if start not in self.by_key or target not in self.by_key:
            raise ValueError("Unknown start or target")
        allowed = set(self.predicates) - {
            "type",
            "inScheme",
            "hasStatutoryStatus",
            "hasPupilTier",
            "isDefinedBy",
            "domain",
            "range",
        }
        queue = deque([(start, [])])
        visited = {start}
        while queue:
            current, path = queue.popleft()
            if current == target:
                for step in path:
                    source, destination = step["from"], step["to"]
                    if step["direction"] == "in":
                        source, destination = destination, source
                    pred = step["predicate"]
                    assertion = self.assertion(source, pred, destination)
                    step.update(
                        predicate=self.predicates[pred]["iri"],
                        cites=assertion["evidence"],
                        assertion_id=assertion["@id"],
                    )
                return {
                    "found": True,
                    "path": path,
                    "source_revision": self.manifest["source_revision"],
                }
            if len(path) >= max(0, min(6, max_steps)):
                continue
            record = self.read(current)
            for direction in ("out", "in"):
                for pred, other in record[direction]:
                    if pred in allowed and other not in visited:
                        visited.add(other)
                        queue.append(
                            (
                                other,
                                path
                                + [
                                    {
                                        "from": current,
                                        "direction": direction,
                                        "predicate": pred,
                                        "to": other,
                                    }
                                ],
                            )
                        )
        return {
            "found": False,
            "path": [],
            "scope": "No path within the selected depth and non-hub predicates.",
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(required=True, dest="command")
    search = subs.add_parser("search")
    search.add_argument("query", nargs="?", default="")
    for name in ("subject", "stage", "kind"):
        search.add_argument("--" + name, default="")
    search.add_argument("--limit", type=int, default=12)
    read = subs.add_parser("read")
    read.add_argument("id")
    edge = subs.add_parser("links")
    edge.add_argument("id")
    edge.add_argument("--direction", choices=["in", "out"], default="out")
    edge.add_argument("--predicate", default="")
    edge.add_argument("--offset", type=int, default=0)
    edge.add_argument("--limit", type=int, default=12)
    path = subs.add_parser("trail")
    path.add_argument("start")
    path.add_argument("target")
    path.add_argument("--max-steps", type=int, default=4)
    cases = subs.add_parser("questions")
    cases.add_argument("--persona", default="")
    cases.add_argument("--kind", default="")
    guide = subs.add_parser("walkthrough")
    guide.add_argument("case_id")
    args = vars(parser.parse_args())
    action = args.pop("command")
    reader = Reader()
    if "id" in args:
        args["slug"] = args.pop("id")
    methods = {
        "search": reader.search,
        "read": reader.read,
        "links": reader.evidence,
        "trail": reader.trail,
        "questions": reader.list_walkthroughs,
        "walkthrough": reader.walkthrough,
    }
    try:
        print(json.dumps(methods[action](**args), indent=2, ensure_ascii=False))
    except (ValueError, KeyError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
