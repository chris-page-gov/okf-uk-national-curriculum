"""Verify release-bound bytes and the producer's first-edition regression cases."""

import argparse
import hashlib
import json
import tomllib
from pathlib import Path
from tempfile import TemporaryDirectory

from corpus import COMMIT, ROOT
from curriculum import Reader


def hashed(file):
    with file.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def store(path, content):
    target = ROOT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(content, ensure_ascii=False, indent=2) + "\n")


def compare(other):
    core = json.loads((ROOT / "data/manifest.json").read_bytes())["sha256"]
    explorer = json.loads((ROOT / "validation/explorer-files.json").read_bytes())
    expected = (
        set(core)
        | set(explorer)
        | {
            "data/manifest.json",
            "validation/explorer-files.json",
            "examples/learning.jsonld",
            "examples/learning-evidence.json",
            "examples/personas.jsonld",
            "examples/personas.yamlld",
            "walkthrough.html",
            "data/ai-comparison.json",
            "data/ai-comparison.yamlld",
            "data/ai-comparison.jsonld",
            "data/ai-comparison-explorer.json",
            "data/walkthroughs.json",
            "data/walkthrough-edges.json.gz",
            "data/walkthrough-comparisons.json",
            "docs/questions.md",
            "evaluation/case-comparisons.md",
        }
    )
    actual = {f.relative_to(other).as_posix() for f in other.rglob("*") if f.is_file()}
    assert actual == expected, (
        sorted(actual - expected)[:10],
        sorted(expected - actual)[:10],
    )
    for name in expected:
        if hashed(ROOT / name) != hashed(other / name):
            raise ValueError("Independent build differs at " + name)
    return {
        "status": "passed",
        "files_compared": len(expected),
        "source_revision": COMMIT,
        "edition_manifest_sha256": hashed(ROOT / "data/manifest.json"),
        "explorer_manifest_sha256": hashed(ROOT / "validation/explorer-files.json"),
    }


def negatives():
    reader = Reader()
    query = reader.search("misleading", "Computing", "Key Stage 1")
    assert (
        query["matched"] > 0
        and reader.search("misleading", "Computing", "Year 14")["matched"] == 0
    )
    sample = reader.read(query["records"][0]["id"])
    assert all(
        s["resource"].startswith("https://github.com/") for s in sample["source"]
    )
    try:
        reader.read("unknown-edition-record")
    except ValueError as error:
        assert "Unknown curriculum identifier" in str(error)
    else:
        raise ValueError("Unknown record accepted")
    with TemporaryDirectory() as temp:
        root = Path(temp)
        (root / "data").mkdir()
        (root / "data/manifest.json").write_bytes(
            (ROOT / "data/manifest.json").read_bytes()
        )
        (root / "data/search.json").write_text("[]")
        try:
            Reader(root)
        except ValueError as error:
            assert "Checksum mismatch" in str(error)
        else:
            raise ValueError("A modified search index passed verification")
    return {
        "status": "passed",
        "source_revision": COMMIT,
        "cases": [
            "Verified source citation",
            "Unknown record rejected",
            "Incompatible filter gives no matches",
            "Corrupt search index rejected",
        ],
    }


def digest_planes(record=False):
    def bind(name, value):
        if record:
            store(name, value)
        elif json.loads((ROOT / name).read_bytes()) != value:
            raise ValueError("Release evidence differs for " + name)

    groups = {
        "control": [
            "okf-explorer.json",
            "okf-bundle.json",
            "okf-bundle.yamlld",
            "okf.semantic.json",
            "okf.publication.json",
            "source/explorer-lock.json",
            "profiles/**/*.schema.json",
            "evaluation/*harness.py",
            "evaluation/gemma_persona_client.py",
            "scripts/check_gemma_personas.py",
            "scripts/check_blind_models.py",
            "scripts/hosted_comparison.py",
            "evaluation/hosted/mark.py",
            "evaluation/hosted/packets.py",
            "evaluation/blind_model_client.py",
            "scripts/case_comparisons.py",
            "scripts/grounded_client.py",
            "package-lock.json",
            "uv.lock",
        ],
        "data": [
            "source/inventory.json",
            "data/manifest.json",
            "validation/explorer-files.json",
            "data/coverage.json",
            "examples/personas.yamlld",
            "examples/personas.jsonld",
            "evaluation/cases.json",
            "source/editorial/walkthroughs.json",
            "source/editorial/timelines.json",
            "source/editorial/worked-answers.json",
            "data/walkthroughs.json",
            "data/walkthrough-edges.json.gz",
            "data/walkthrough-comparisons.json",
            "evaluation/persona-cases.json",
            "evaluation/*.jsonl",
            "evaluation/trial-evidence/*.txt",
            "source/editorial/ai-comparison/*.json",
            "evaluation/ai-comparison/*.json",
            "evaluation/ai-comparison/*.jsonl",
            "data/ai-comparison*.*",
            "validation/evaluation-trials.json",
            "validation/gemma-personas.json",
            "validation/blind-models.json",
            "validation/hosted-models.json",
            "evaluation/hosted/*.jsonl",
            "evaluation/hosted/recommendations.json",
            "evaluation/blind-model-recommendations.json",
            "evaluation/blind-model-weights.json",
            "validation/mcp-answer-retest.json",
            "validation/grounded-client.json",
        ],
        "presentation": [
            "docs/ai-comparison/*.md",
            "index.html",
            "ai-comparison.html",
            "evaluation.html",
            "walkthroughs.html",
            "walkthrough.html",
            "web/*",
            "docs/questions.md",
            "evaluation/results-summary.md",
            "evaluation/gemma-personas.md",
            "evaluation/blind-model-comparison.md",
            "evaluation/hosted/*.md",
            "evaluation/case-comparisons.md",
            "domain-profile/consumer-lock.json",
            "data/explorer/presentation.json",
            "data/explorer/labels.json",
        ],
    }
    artefacts = []
    for plane, patterns in groups.items():
        files = {
            file.relative_to(ROOT).as_posix(): hashed(file)
            for pattern in patterns
            for file in ROOT.glob(pattern)
            if file.is_file()
        }
        name = "validation/digests/" + plane + "-plane.json"
        bind(name, dict(sorted(files.items())))
        root = {"path": name, "sha256": hashed(ROOT / name)}
        bind("validation/digests/" + plane + "-plane-root.json", root)
        artefacts.append(root)
    return {
        "producer": {
            "name": "okf-uk-national-curriculum",
            "version": tomllib.loads((ROOT / "pyproject.toml").read_text())["project"][
                "version"
            ],
        },
        "source_revision": COMMIT,
        "artifacts": artefacts,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compare", type=Path)
    parser.add_argument(
        "--record", action="store_true", help="Save the observed results in validation/"
    )
    args = parser.parse_args()
    if args.compare:
        name = "rebuild"
        result = compare(args.compare)
    else:
        name = "negative-cases"
        result = negatives()
        if args.record:
            store("validation/release-manifest.json", digest_planes(record=True))
        elif digest_planes() != json.loads(
            (ROOT / "validation/release-manifest.json").read_bytes()
        ):
            raise ValueError("Release manifest differs from current source planes")
    if args.record:
        store("validation/" + name + ".json", result)
    print(json.dumps(result, indent=2))
