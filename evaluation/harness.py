#!/usr/bin/env python3
"""Small, dependency-free harness for blinded curriculum answer trials."""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import shlex
import subprocess
import sys
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
CASES = HERE / "cases.json"
RUNS = HERE / "runs.jsonl"
GRADES = HERE / "grades.jsonl"


def load_cases():
    base = json.loads(CASES.read_text(encoding="utf-8"))["cases"]
    personas = json.loads((HERE / "persona-cases.json").read_text(encoding="utf-8"))["cases"]
    return base + personas


def append_jsonl(path: Path, row: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")


def source_receipts(root: Path, case: dict) -> list[dict]:
    rows = []
    for rel in case["sources"]:
        file = root / rel.split("#", 1)[0]
        if not file.is_file():
            file = HERE / "references" / "upstream" / rel.split("#", 1)[0]
        rows.append({"path": rel, "sha256": hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else None})
    return rows


def prompt(case: dict, include_persona: bool = False, evidence: str = "") -> str:
    persona = f"Audience: {case['persona']}\n" if include_persona else ""
    material = f"\nPinned source evidence (use this as the basis for your answer):\n{evidence}\n" if evidence else ""
    return ("Answer using only the supplied task and evidence. Do not guess missing facts; "
            "say what you cannot verify. Keep the answer concise.\n\n"
            f"{persona}Task: {case['task']}\n{material}")


def cmd_list(_args):
    for case in load_cases():
        print(f"{case['id']}  {case['persona']} — {case['task']}")


def cmd_verify(args):
    root = Path(args.source_root).expanduser().resolve()
    lock = json.loads((HERE / "source-lock.json").read_text(encoding="utf-8"))
    try:
        revision = subprocess.run(["git", "-C", str(root), "rev-parse", "HEAD"], text=True, capture_output=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        revision = None
    failures = []
    for rel, expected in lock["files"].items():
        path = root / rel
        if not path.is_file():
            path = HERE / "references" / "upstream" / rel
        actual = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        if actual != expected:
            failures.append(f"{rel}: expected {expected}, got {actual}")
    if failures:
        print("Source verification failed:\n- " + "\n- ".join(failures), file=sys.stderr)
        raise SystemExit(1)
    message = f"Verified {len(lock['files'])} SHA-256 source receipts for upstream {lock['commit']}."
    if revision and revision != lock["commit"]:
        message += " The checkout Git revision differs; all pinned source file bytes match."
    print(message)


def cmd_prompt(args):
    case = next(c for c in load_cases() if c["id"] == args.case)
    print(prompt(case, args.persona), end="")


def cmd_run(args):
    root = Path(args.source_root).expanduser().resolve()
    cases = load_cases()
    if args.case:
        wanted = set(args.case)
        cases = [c for c in cases if c["id"] in wanted]
    if args.task_type:
        cases = [c for c in cases if c.get("task_type") == args.task_type]
    if not cases:
        raise SystemExit("No matching cases")
    if args.shuffle:
        import random
        random.SystemRandom().shuffle(cases)
    session = str(uuid.uuid4())
    key = {}
    command = shlex.split(args.command) if args.command else None
    if args.client == "command" and not command:
        raise SystemExit("--client command requires --command with a local/free client invocation")
    for index, case in enumerate(cases, 1):
        alias = f"{session[:8]}-{index:02d}" if args.blind else case["id"]
        evidence_file = Path(args.evidence_dir) / f"{case['id']}.txt" if args.evidence_dir else None
        evidence = evidence_file.read_text(encoding="utf-8") if evidence_file and evidence_file.is_file() else ""
        p = prompt(case, args.persona, evidence)
        print(f"\n[{alias}] {p}", end="", flush=True)
        if args.client in {"human", "codex-manual"}:
            label = "human response" if args.client == "human" else "existing Codex response (same session; not an independent model run)"
            print(f"Enter {label}; finish with a line containing only .END")
            lines = []
            while True:
                line = sys.stdin.readline()
                if not line or line.rstrip("\r\n") == ".END":
                    break
                lines.append(line.rstrip("\r\n"))
            answer = "\n".join(lines)
        else:
            result = subprocess.run(command, input=p, text=True, capture_output=True, check=False)
            lines = result.stdout.splitlines()
            metadata = [line.removeprefix("@@CLIENT_METADATA@@") for line in lines if line.startswith("@@CLIENT_METADATA@@")]
            answer = "\n".join(line for line in lines if not line.startswith("@@CLIENT_METADATA@@"))
            if result.returncode:
                print(f"\nClient exited {result.returncode}: {result.stderr[:1000]}", file=sys.stderr)
        if args.client != "command":
            metadata = []
        key[alias] = case["id"]
        append_jsonl(RUNS, {
            "schema": "curriculum-evaluation-run.v1", "run_id": str(uuid.uuid4()),
            "session_id": session, "blind_alias": alias, "case_id": case["id"],
            "client_type": args.client, "client_label": args.label or args.client,
            "model_or_human_id": args.model, "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
            "source_commit": "bbeadfe17683104f1cefe6bbd226fbb6de5a6870",
            "prompt_sha256": hashlib.sha256(p.encode("utf-8")).hexdigest(),
            "evidence_receipt": ({"path": str(evidence_file), "sha256": hashlib.sha256(evidence_file.read_bytes()).hexdigest()} if evidence_file and evidence_file.is_file() else None),
            "source_receipts": source_receipts(root, case), "answer": answer,
            "client_metadata": metadata,
            "client_error_excerpt": result.stderr[-2000:] if args.client == "command" and result.returncode else None,
            "client_exit_code": result.returncode if args.client == "command" else None
        })
        print(f"\nSaved response for {alias}.")
    if args.blind:
        keypath = HERE / f"blind-key-{session}.json"
        keypath.write_text(json.dumps({"session_id": session, "mapping": key}, indent=2) + "\n", encoding="utf-8")
        print(f"Evaluator key: {keypath}")


def cmd_grade(args):
    runs = [json.loads(line) for line in RUNS.read_text(encoding="utf-8").splitlines() if line.strip()]
    run = next((r for r in reversed(runs) if r["blind_alias"] == args.alias), None)
    if not run:
        raise SystemExit("No run found for alias")
    case = next(c for c in load_cases() if c["id"] == run["case_id"])
    print("\nResponse:\n" + run["answer"])
    print("\nScore each criterion: 0=absent/wrong, 1=partial, 2=accurate and useful.")
    scores = []
    for i, criterion in enumerate(case["expected"], 1):
        while True:
            raw = input(f"{i}. {criterion} [0/1/2]: ").strip()
            if raw in {"0", "1", "2"}:
                scores.append(int(raw)); break
    for i, check in enumerate(case["failure_checks"], 1):
        print(f"Failure check {i}: {check}")
    while True:
        raw_flags = input("Failure checks observed (comma-separated numbers, or none): ").strip()
        if raw_flags.lower() in {"", "none"}:
            flagged = []
            break
        values = [value.strip() for value in raw_flags.split(",")]
        if all(value.isascii() and value.isdigit() for value in values):
            flagged = sorted({int(value) for value in values})
            if all(1 <= value <= len(case["failure_checks"]) for value in flagged):
                break
        print("Choose only the failure-check numbers displayed above.")
    notes = input("Grader note (optional): ").strip()
    append_jsonl(GRADES, {"schema":"curriculum-evaluation-grade.v1", "run_id":run["run_id"],
                          "alias":args.alias, "case_id":case["id"], "grader_id":args.grader,
                          "timestamp_utc":dt.datetime.now(dt.timezone.utc).isoformat(),
                          "scores":scores, "max_score":2*len(scores), "weighted_score":sum(s*w for s,w in zip(scores,case["weights"])),
                          "weighted_max":2*sum(case["weights"]), "failure_checks":flagged, "notes":notes})
    print("Grade recorded. Repeat independently with a second grader for adjudication; do not average away a critical failure.")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(required=True)
    q = sub.add_parser("list"); q.set_defaults(func=cmd_list)
    q = sub.add_parser("verify-source", help="check pinned checkout and file digests")
    q.add_argument("--source-root", default=os.environ.get("CURRICULUM_SOURCE_ROOT", str(HERE.parent / "source" / "upstream")))
    q.set_defaults(func=cmd_verify)
    q = sub.add_parser("prompt"); q.add_argument("case"); q.add_argument("--persona", action="store_true"); q.set_defaults(func=cmd_prompt)
    q = sub.add_parser("run"); q.add_argument("--source-root", default=os.environ.get("CURRICULUM_SOURCE_ROOT", str(HERE.parent / "source" / "upstream")))
    q.add_argument("--case", action="append", help="case ID to include; repeat to select several")
    q.add_argument("--task-type", choices=["discovery", "application", "correction"], help="run all cases of one task type")
    q.add_argument("--client", choices=["human", "codex-manual", "command"], default="human")
    q.add_argument("--command", help="argv as quoted command text; invoked without a shell, with prompt on stdin")
    q.add_argument("--evidence-dir", help="optional folder of <case-id>.txt source excerpts to add to prompts")
    q.add_argument("--label", help="client name/version for receipts"); q.add_argument("--model", help="exact model identifier, or human evaluator ID")
    q.add_argument("--persona", action="store_true", help="include persona context (for a persona-aware trial)")
    q.add_argument("--blind", action="store_true", help="random session aliases; mapping saved in evaluator-only key")
    q.add_argument("--shuffle", action="store_true"); q.set_defaults(func=cmd_run)
    q = sub.add_parser("grade"); q.add_argument("alias"); q.add_argument("--grader", required=True); q.set_defaults(func=cmd_grade)
    args = p.parse_args(); args.func(args)


if __name__ == "__main__":
    main()
