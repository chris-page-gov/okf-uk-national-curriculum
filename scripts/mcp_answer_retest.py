"""Retest the computing question on a local HTTP client with source and role labels."""

import argparse
import asyncio
import hashlib
import json
from pathlib import Path
from urllib.request import ProxyHandler, Request, build_opener

from corpus import COMMIT, ROOT
from mcp_answer_trial import packet

BASELINE = ROOT / "validation/mcp-answer.json"


def prepare(trace, evidence):
    roles = ["content group", "selected statement", "publisher example"]
    sources = [
        {"record_role": role, **row} for role, row in zip(roles, evidence, strict=True)
    ]
    question = json.loads(BASELINE.read_bytes())["question"]
    prompt = (
        "Answer only from the supplied source records. For each claim preserve the "
        "record role, its exact status if present, and its citation letter. "
        "For an unrecorded detail state the limit of the evidence.\nQuestion: "
        + question
        + "\nRecords:\n"
        + json.dumps(sources, ensure_ascii=False)
    )
    return {
        "source_revision": COMMIT,
        "source": sources,
        "mcp_trace": trace,
        "question": question,
        "prompt": prompt,
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=18145)
    parser.add_argument("--model-file", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.model_file.open("rb") as stream:
        digest = hashlib.file_digest(stream, "sha256").hexdigest()
    trial = prepare(*asyncio.run(packet()))
    opener = build_opener(ProxyHandler({}))
    base = f"http://127.0.0.1:{args.port}/v1/"
    with opener.open(base + "models", timeout=20) as response:
        models = json.load(response)["data"]
    (model,) = [m["id"] for m in models if Path(m["id"]).name == args.model_file.name]
    body = {
        "model": model,
        "messages": [{"role": "user", "content": trial["prompt"]}],
        "temperature": 0,
        "seed": 123,
        "max_tokens": 600,
    }
    request = Request(
        base + "chat/completions",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json"},
    )
    with opener.open(request, timeout=240) as response:
        choice = json.load(response)["choices"][0]
    answer = choice["message"]["content"].strip()
    if not answer or choice["finish_reason"] != "stop":
        raise ValueError("The client did not finish an answer")
    trial.update(
        model=args.model_file.name,
        model_sha256=digest,
        seed=123,
        client="Local llama.cpp HTTP chat client",
        answer=answer,
        answer_sha256=hashlib.sha256(answer.encode()).hexdigest(),
    )
    args.output.write_text(json.dumps(trial, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
