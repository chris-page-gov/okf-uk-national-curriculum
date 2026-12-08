"""Run a pinned local model on the 84 frozen Gemma 12B user prompts."""

import argparse
import json
import uuid
from urllib.request import Request, urlopen

import gemma_persona_client as baseline

MODELS = {
    "qwen3-4b": (
        "curriculum-qwen3:4b-q4_k_m",
        "161eeb15fa4f80a2502793f991cd3490fd5905b1ae6e5e15fd57fd9d196e3be4",
    ),
    "qwen35-9b": (
        "qwen3.5:9b-q4_K_M",
        "56671c2ab9385f9cfcb404638e32cd62d88e3501d44822208363c010179a3c90",
    ),
    "gemma4-26b": (
        "gemma4:26b-a4b-it-q4_K_M",
        "5571076f3d70050487b26b341705799e0ab29b808164f90d20d4cf84f699d251",
    ),
}


def packets(key):
    tag, digest = MODELS[key]
    originals = {r["case_id"]: r for r in baseline.rows("gemma-persona-runs.jsonl")}
    for case, _, raw in baseline.packets():
        original = originals[case["id"]]
        if baseline.sha(raw) != original["request_sha256"]:
            raise ValueError(f"Gemma input mismatch for {case['id']}")
        payload = json.loads(raw)
        payload["model"] = tag
        if key == "qwen3-4b":
            # Qwen's official single-user template with enable_thinking=False.
            # The pinned weights are identical to the historical Qwen3 revision trial.
            user = payload.pop("messages")[0]["content"]
            payload["raw"] = True
            payload["prompt"] = (
                "<|im_start|>user\n" + user + "<|im_end|>\n"
                "<|im_start|>assistant\n<think>\n\n</think>\n\n"
            )
        yield case, original, json.dumps(payload, ensure_ascii=False).encode(), digest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model_key", choices=MODELS)
    parser.add_argument("--port", required=True, type=int)
    parser.add_argument("--case", help="Replay one case ID")
    args = parser.parse_args()
    tag, digest = MODELS[args.model_key]
    server = f"http://127.0.0.1:{args.port}/api"
    with urlopen(server + "/tags", timeout=15) as r:
        installed = json.load(r)["models"]
    if not any(m["name"] == tag and m["digest"] == digest for m in installed):
        raise SystemExit(f"Install the pinned {tag} model first")
    with urlopen(server + "/version", timeout=15) as r:
        runtime = json.load(r)["version"]
    found = False
    for case, original, raw, _ in packets(args.model_key):
        if args.case not in (None, case["id"]):
            continue
        found = True
        request = Request(
            server + ("/generate" if args.model_key == "qwen3-4b" else "/chat"),
            data=raw,
            headers={"Content-Type": "application/json"},
        )
        with urlopen(request, timeout=900) as r:
            result = json.load(r)
        if result.get("done") is not True or result["model"] != tag:
            raise ValueError(f"Incomplete inference for {case['id']}")
        message = (
            {"role": "assistant", "content": result.pop("response")}
            if args.model_key == "qwen3-4b"
            else result.pop("message")
        )
        if message["role"] != "assistant" or message.get("tool_calls"):
            raise ValueError(f"Unexpected model output for {case['id']}")
        run = {
            "schema": "curriculum-blind-model-run.v1",
            "model_key": args.model_key,
            "case_id": case["id"],
            "run_id": str(uuid.uuid4()),
            "gemma12_run_id": original["run_id"],
            "source_commit": original["source_commit"],
            "evidence_receipt": original["evidence_receipt"],
            "source_receipts": original["source_receipts"],
            "prompt_sha256": original["prompt_sha256"],
            "request_sha256": baseline.sha(raw),
            "manifest_sha256": digest,
            "runtime_version": runtime,
            "result": result,
            "answer": message["content"],
        }
        if message.get("thinking"):
            run["thinking"] = message["thinking"]
        print(json.dumps(run, ensure_ascii=False), flush=True)
    if not found:
        raise SystemExit("Unknown case")


if __name__ == "__main__":
    main()
