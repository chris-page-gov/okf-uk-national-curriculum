"""Export the exact blind user messages for hosted-client replay."""

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from gemma_persona_client import packets, sha


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", help="Write one case's exact message bytes to stdout")
    args = parser.parse_args()
    found = False
    for case, first, body in packets():
        if args.case and args.case != case["id"]:
            continue
        message = json.loads(body)["messages"][0]["content"]
        digest = sha(message.encode())
        if digest != first["prompt_sha256"]:
            raise ValueError("Frozen message differs for " + case["id"])
        if args.case:
            sys.stdout.buffer.write(message.encode())
        else:
            print(
                json.dumps(
                    {"case_id": case["id"], "prompt_sha256": digest, "prompt": message},
                    ensure_ascii=False,
                )
            )
        found = True
    if not found:
        parser.error("Unknown case ID")


if __name__ == "__main__":
    main()
