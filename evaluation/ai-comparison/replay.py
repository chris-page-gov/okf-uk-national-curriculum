"""Replay the recorded requests against an already installed model. Writes results to stdout."""

import argparse
import json
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent


def read_api(url, body=None):
    encoded = json.dumps(body, ensure_ascii=False).encode() if body is not None else None
    req = Request(url, data=encoded, headers={"Content-Type": "application/json"})
    with urlopen(req, timeout=90) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=11434)
    parser.add_argument("--case", help="Run one case ID")
    args = parser.parse_args()
    base = f"http://127.0.0.1:{args.port}/api"
    installed = read_api(base + "/tags")["models"]
    pack = json.loads((ROOT / "cases.json").read_text())
    if not any(model["digest"] == pack["model_digest"] and model["name"] == pack["model"] for model in installed):
        raise SystemExit("The recorded local model tag and digest must already be installed.")
    cases = [row for row in pack["cases"] if args.case in (None, row["id"])]
    if not cases:
        raise SystemExit("Unknown case")
    for row in cases:
        request = {"model": pack["model"], "stream": False, "system": pack["system"],
                   "prompt": row["prompt"], "options": pack["options"]}
        answer = read_api(base + "/generate", request)
        answer.pop("context", None)
        print(json.dumps({"case": row["id"], "result": answer}, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
