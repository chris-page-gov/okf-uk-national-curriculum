"""Replay the three frozen five-question conditions against pinned local Gemma weights."""

import argparse
import hashlib
import json
from urllib.request import Request, urlopen

from typed_client import HERE, request as typed_request


TAG = "gemma4:12b-it-q4_K_M"
DIGEST = "6114515d63c17436a7c0417d82820ac65ad643e2806c5a3c89cb62846436ed0b"


def encode(payload):
    return json.dumps(payload, ensure_ascii=False).encode("utf-8")


def experiments():
    pack = json.loads((HERE / "cases.json").read_bytes())
    for case in pack["cases"]:
        arm = "retest" if "retest_of" in case else "initial"
        yield arm, case.get("retest_of", case["id"]), "/api/generate", {
            "model": TAG, "stream": False, "think": False,
            "system": pack["system"], "prompt": case["prompt"], "options": pack["options"],
        }
    for case in json.loads((HERE / "typed-cases.json").read_bytes()):
        original = typed_request(case)
        yield "typed", case["id"], "/api/chat", {
            "model": TAG, "stream": False, "think": False, "messages": original["messages"],
            "options": {
                "temperature": original["temperature"], "seed": original["seed"],
                "num_predict": original["max_tokens"], "num_ctx": 3072, "num_thread": 6, "num_gpu": 0,
            },
        }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, required=True, help="Port of the local Ollama server")
    parser.add_argument("--arm", choices=("initial", "retest", "typed"))
    parser.add_argument("--case", choices=("editions", "statement-example", "inference", "evidence", "proposal"))
    args = parser.parse_args()
    base = f"http://127.0.0.1:{args.port}"
    with urlopen(base + "/api/tags", timeout=15) as response:
        installed = json.load(response)["models"]
    if not any(m["name"] == TAG and m["digest"] == DIGEST for m in installed):
        raise SystemExit("Install the recorded Gemma tag and manifest digest before replay.")
    for arm, case, path, payload in experiments():
        if args.arm not in (None, arm) or args.case not in (None, case):
            continue
        raw = encode(payload)
        req = Request(base + path, data=raw, headers={"Content-Type": "application/json"})
        with urlopen(req, timeout=600) as response:
            result = json.load(response)
        result.pop("context", None)
        if result.get("model") != TAG or not result.get("done"):
            raise ValueError(f"Incomplete inference for {arm}/{case}")
        row = {"arm": arm, "case": case, "request_sha256": hashlib.sha256(raw).hexdigest(), "result": result}
        print(json.dumps(row, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
