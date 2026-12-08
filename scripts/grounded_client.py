"""Test a local model choosing a catalogue question and returning its cited MCP answer."""

import argparse
import asyncio
import hashlib
import json
import sys
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener

from corpus import COMMIT, ROOT
from curriculum import Reader
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

OUTPUT = ROOT / "validation/grounded-client.json"


def prompt_for(item, catalogue):
    choices = sorted(
        (c["id"], c["question"]) for c in catalogue if c["persona"] == item["persona"]
    )
    return (
        "Select the case for the question from this catalogue. Return only its case ID. "
        "If none is an exact match, return UNKNOWN.\nQuestion: "
        + item["question"]
        + "\nCatalogue:\n"
        + json.dumps(choices, ensure_ascii=False)
    )


def hash_text(text):
    return hashlib.sha256(text.encode()).hexdigest()


def may_display(question, selected, guide):
    return selected == guide["case_id"] and question == guide["question"]


def resolve(item, selection, catalogue):
    identified = [
        candidate["id"]
        for candidate in catalogue
        if candidate["persona"] == item["persona"]
        and candidate["question"] == item["question"]
    ]
    if selection in identified:
        return selection, "model-selected"
    if len(identified) == 1:
        return identified[0], "unique-exact-question"
    return None, "withheld"


def delivered(guide):
    return {
        k: guide[k]
        for k in (
            "case_id",
            "worked_answer",
            "authority",
            "sources",
            "graph_citations",
            "source_revision",
        )
    }


async def collect(port, model_file):
    opener = build_opener(ProxyHandler({}))
    base = f"http://127.0.0.1:{port}"
    with opener.open(base + "/props", timeout=15) as response:
        props = json.load(response)
    if not Path(props["model_path"]).samefile(model_file):
        raise ValueError("The local inference server has a different model loaded")
    with model_file.open("rb") as stream:
        model_digest = hashlib.file_digest(stream, "sha256").hexdigest()
    with opener.open(base + "/v1/models", timeout=15) as response:
        (model,) = json.load(response)["data"]
    params = StdioServerParameters(
        command=sys.executable, args=[str(ROOT / "scripts/mcp_server.py")]
    )
    trials = []
    async with stdio_client(params) as channels, ClientSession(*channels) as session:
        await session.initialize()

        async def call(name, args):
            result = await session.call_tool(name, args)
            if result.isError:
                raise ValueError(f"MCP call failed: {name}")
            return json.loads(result.content[0].text)

        catalogue = (await call("list_curriculum_questions", {}))["cases"]
        by_id = {c["id"]: c for c in catalogue}
        for ident in sorted(by_id):
            item = by_id[ident]
            prompt = prompt_for(item, catalogue)
            payload = {
                "model": model["id"],
                "messages": [{"role": "user", "content": prompt}],
                "seed": 123,
                "temperature": 0,
                "max_tokens": 80,
            }
            request = Request(
                base + "/v1/chat/completions",
                data=json.dumps(payload).encode(),
                headers={"Content-Type": "application/json"},
            )
            with opener.open(request, timeout=90) as response:
                reply = json.load(response)["choices"][0]
            if reply["finish_reason"] != "stop":
                raise ValueError("The local model did not finish the selection")
            raw = reply["message"]["content"]
            selected = raw.strip()
            trial = {
                "case_id": ident,
                "question": item["question"],
                "prompt_sha256": hash_text(prompt),
                "model_selection": raw,
                "delivered": None,
            }
            resolved, trial["route"] = resolve(item, selected, catalogue)
            if resolved:
                guide = await call("read_curriculum_walkthrough", {"case_id": resolved})
                if may_display(item["question"], resolved, guide):
                    trial["delivered"] = delivered(guide)
            trials.append(trial)
    return {
        "source_commit": COMMIT,
        "model_file": model_file.name,
        "model_sha256": model_digest,
        "seed": 123,
        "temperature": 0,
        "client": "Local llama.cpp HTTP selector and stdio MCP reader",
        "scope": "Open-book catalogue selection. Any delivered answer is the exact editorial text.",
        "trials": trials,
    }


def verify(receipt):
    reader = Reader()
    cases = reader.list_walkthroughs()["cases"]
    by_id = {c["id"]: c for c in cases}
    assert receipt["source_commit"] == COMMIT
    assert (
        receipt["model_sha256"]
        == "7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5"
    )
    assert [t["case_id"] for t in receipt["trials"]] == sorted(by_id)
    accepted = 0
    recovered = 0
    for t in receipt["trials"]:
        item = by_id[t["case_id"]]
        assert item["question"] == t["question"]
        assert t["prompt_sha256"] == hash_text(prompt_for(item, cases))
        selected = t["model_selection"].strip()
        resolved, route = resolve(item, selected, cases)
        assert t["route"] == route
        recovered += route == "unique-exact-question"
        guide = reader.walkthrough(resolved) if resolved else None
        expected = None
        if guide and may_display(t["question"], resolved, guide):
            expected = delivered(guide)
            accepted += 1
        assert t["delivered"] == expected
        assert not may_display(
            "A different question", item["id"], reader.walkthrough(item["id"])
        )
    assert resolve(
        {"question": "Unknown question", "persona": item["persona"]}, item["id"], cases
    ) == (None, "withheld")
    assert resolve(item, "MISSING", [item, item]) == (None, "withheld")
    return {
        "model_selected": accepted - recovered,
        "unique_exact_question_recovery": recovered,
        "matched_and_returned_verbatim": accepted,
        "withheld": len(receipt["trials"]) - accepted,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--model-file",
        type=Path,
        help="Collect fresh observations from this local model",
    )
    parser.add_argument("--port", type=int, default=18149)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    if args.model_file:
        result = asyncio.run(collect(args.port, args.model_file))
        summary = verify(result)
        args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n")
    else:
        summary = verify(json.loads(args.output.read_bytes()))
    print(json.dumps(summary, indent=2))
