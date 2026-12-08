"""Run evidence-only revisions for every Qwen persona answer that missed a criterion.

Starts a local llama.cpp HTTP server bound to loopback, provides the prior answer
and digest-pinned source excerpt, and appends auditable run receipts. It never
sends requests to a hosted API and never shows the gold rubric to the model.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import time
import uuid
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import URLError
from urllib.request import ProxyHandler, Request, build_opener, urlopen

ROOT = Path(__file__).resolve().parent.parent
CASE_ROWS = json.loads((ROOT / "evaluation/persona-cases.json").read_text())["cases"]
CASES = {c["id"]: c for c in CASE_ROWS}
RUNS = [
    json.loads(x)
    for x in (ROOT / "evaluation/runs.jsonl").read_text().splitlines()
    if x.strip()
]
RUN = {r["run_id"]: r for r in RUNS}
_assessment_path = ROOT / "evaluation/qwen-persona-assessments.jsonl"
ASSESS = (
    [json.loads(x) for x in _assessment_path.read_text().splitlines() if x.strip()]
    if _assessment_path.exists()
    else []
)
REMEDIATION_RUNS = [
    json.loads(x)
    for x in (ROOT / "evaluation/remediation-runs.jsonl").read_text().splitlines()
    if x.strip()
]
REMEDIATION_ASSESS = [
    json.loads(x)
    for x in (ROOT / "evaluation/remediation-assessments.jsonl")
    .read_text()
    .splitlines()
    if x.strip()
]


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def make_prompt(run):
    c = CASES[run["case_id"]]
    receipt = run.get("evidence_receipt") or {}
    ep = ROOT / receipt.get("path", "")
    if not ep.is_file():
        raise ValueError("missing pinned evidence excerpt")
    if not ep.resolve().is_relative_to(ROOT.resolve()):
        raise ValueError("evidence excerpt path escapes checkout")
    if sha_file(ep) != receipt.get("sha256"):
        raise ValueError("evidence excerpt digest mismatch")
    for source in run.get("source_receipts", []):
        relative_source = source["path"].split("#", 1)[0]
        source_path = ROOT / "source/upstream" / relative_source
        if not source_path.is_file():
            source_path = ROOT / "evaluation/references/upstream" / relative_source
        if not source_path.is_file() or sha_file(source_path) != source["sha256"]:
            raise ValueError("source receipt is unresolved or has a digest mismatch")
    ev = ep.read_text()
    return (
        "Revise the previous answer to the task below. Use only the supplied source excerpt. "
        "Check factual claims against the excerpt, correct or withdraw unsupported statements, and say clearly when a requested fact is not established. "
        "Give a concise and useful response with file and line locators where available. Do not infer legal effect, commencement dates, pupil attainment or needs, accessibility conformance, inverse graph relationships, or missing data unless the excerpt establishes them. "
        "Do not invent facts to fill gaps.\n\nTASK\n"
        + c["task"]
        + "\n\nPREVIOUS ANSWER\n"
        + run["answer"]
        + "\n\nPINNED SOURCE EXCERPT\n"
        + ev
    )


def followup_targets():
    """Every flagged response plus selected examples of recurring evidence gaps."""
    flagged = {a["case_id"] for a in REMEDIATION_ASSESS if a.get("failure_checks")}
    recurring = {
        "P-CONTENT_ACCESSIBILITY_REVIEWER-DIS",
        "P-CARER-DIS",
        "P-SEND_LEAD-APP",
        "P-PUPIL_KS2-DIS",
        "P-AI_INTEGRATOR-DIS",
        "P-DATA_STEWARD-COR",
        "P-DATA_STEWARD-APP",
        "P-TRUST_DATA_LEAD-COR",
        "P-RESEARCHER-DIS",
        "P-EAL_TEACHER-APP",
        "P-ACCESSIBILITY_LEAD-APP",
    }
    selected = flagged | recurring
    latest = {}
    for r in REMEDIATION_RUNS:
        if r.get("case_id") in selected:
            latest[r["case_id"]] = r
    return [latest[k] for k in sorted(selected) if k in latest]


def make_followup_prompt(run):
    c = CASES[run["case_id"]]
    receipt = run.get("evidence_receipt") or {}
    ep = ROOT / receipt.get("path", "")
    if not ep.is_file() or sha_file(ep) != receipt.get("sha256"):
        raise ValueError("follow-up evidence excerpt is missing or changed")
    ev = ep.read_text()
    return (
        "Review and improve the previous answer to the task. Check every claim against the supplied source excerpt. "
        "Correct contradictions, remove unsupported conclusions, preserve material caveats, and give the requested practical answer. "
        "Use source line locators where available. If the excerpt does not establish a requested fact, say so plainly. "
        "Do not invent facts, dates, relationships, legal effect, or conformance claims. Do not mention evaluation criteria.\n\nTASK\n"
        + c["task"]
        + "\n\nPREVIOUS ANSWER\n"
        + run["answer"]
        + "\n\nPINNED SOURCE EXCERPT\n"
        + ev
    )


def targets(all_personas=False):
    if all_personas:
        sessions = {
            "b2e49172-cf32-4e44-b3fd-4fcb898ec9a3",
            "1f8f1e90-ad27-4aa3-91d6-b0dd718e914d",
            "00869029-0b53-44bb-b1d5-44192bfe51e7",
        }
        chosen = {}
        for r in RUNS:
            if (
                r.get("session_id") in sessions
                and r.get("client_exit_code") == 0
                and r.get("case_id", "").startswith("P-")
            ):
                chosen.setdefault(
                    r["case_id"],
                    {
                        "run_id": r["run_id"],
                        "case_id": r["case_id"],
                        "unmet_criterion_indices": [],
                        "failure_indices": [],
                        "failure_checks": [],
                        "criteria": [],
                    },
                )
        if len(chosen) != 84:
            raise ValueError(f"expected 84 canonical persona runs, found {len(chosen)}")
        return list(chosen.values())
    # New assessments for the 63 previously ungraded tasks.
    target = {a["run_id"]: a for a in ASSESS if a["unmet_criterion_indices"]}
    # Retain and extend the earlier purposive 21 marked Qwen cases; include any
    # negative-control flag even when its numeric score happens to be full.
    grades = [
        json.loads(x)
        for x in (ROOT / "evaluation/grades.jsonl").read_text().splitlines()
        if x.strip()
    ]
    for g in grades:
        r = RUN.get(g["run_id"])
        if (
            not r
            or "Qwen2.5 1.5B" not in r.get("model_or_human_id", "")
            or not r.get("case_id", "").startswith("P-")
            or r.get("client_exit_code") != 0
        ):
            continue
        bad = bool(g.get("failure_checks")) or any(x < 2 for x in g.get("scores", []))
        if bad:
            c = CASES[r["case_id"]]
            target[r["run_id"]] = {
                "run_id": r["run_id"],
                "case_id": r["case_id"],
                "unmet_criterion_indices": [
                    i for i, x in enumerate(g.get("scores", [])) if x < 2
                ],
                "failure_indices": list(range(len(g.get("failure_checks", [])))),
                "failure_checks": g.get("failure_checks", []),
                "criteria": [
                    {
                        "index": i,
                        "criterion": c["expected"][i]
                        if i < len(c["expected"])
                        else "Additional flagged negative control",
                        "score": g["scores"][i] if i < len(g.get("scores", [])) else 0,
                    }
                    for i in range(len(c["expected"]))
                ],
            }
    return list(target.values())


def wait_ready(base, proc):
    for _ in range(180):
        if proc.poll() is not None:
            raise RuntimeError("local inference server exited before readiness")
        try:
            with urlopen(base + "/health", timeout=2) as resp:
                if resp.status == 200:
                    return
        except (URLError, TimeoutError, ConnectionError):
            time.sleep(1)
    raise RuntimeError("local inference server readiness timed out")


def ask(base, prompt):
    body = json.dumps(
        {
            "model": "local-qwen3-4b",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.1,
            "max_tokens": 280,
        }
    ).encode()
    req = Request(
        base + "/v1/chat/completions",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    opener = build_opener(ProxyHandler({}))
    with opener.open(req, timeout=900) as resp:
        data = json.loads(resp.read())
    return (data["choices"][0]["message"].get("content") or "").strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model-file", type=Path, required=True)
    ap.add_argument("--server-binary", type=Path, required=True)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--port", type=int, default=18145)
    ap.add_argument(
        "--all-personas",
        action="store_true",
        help="run the canonical 84-case set as a separate control cohort",
    )
    ap.add_argument(
        "--follow-up",
        action="store_true",
        help="revise flagged and recurrent-gap Qwen3 cases",
    )
    ap.add_argument(
        "--output", type=Path, default=ROOT / "evaluation/remediation-runs.jsonl"
    )
    ap.add_argument("--prepare-only", action="store_true")
    args = ap.parse_args()
    cohort = (
        "follow_up"
        if args.follow_up
        else ("all_84_control" if args.all_personas else "targeted_remediation")
    )
    batch = followup_targets() if args.follow_up else targets(args.all_personas)
    prior = set()
    if args.output.exists():
        previous = [
            json.loads(x) for x in args.output.read_text().splitlines() if x.strip()
        ]
        prior = (
            {r["original_run_id"] for r in previous}
            if args.all_personas
            else {
                (r["original_run_id"], r.get("cohort", "targeted_remediation"))
                for r in previous
            }
        )
    batch = [
        a
        for a in batch
        if (
            a["run_id"] not in prior
            if args.all_personas
            else (a["run_id"], cohort) not in prior
        )
    ]
    if args.limit:
        batch = batch[: args.limit]
    prepared = []
    for a in batch:
        if args.follow_up:
            r = a
        else:
            r = RUN[a["run_id"]]
        prompt = make_followup_prompt(r) if args.follow_up else make_prompt(r)
        receipt = r.get("evidence_receipt")
        prepared.append((a, r, prompt, receipt))
    if args.prepare_only:
        for a, r, p, e in prepared:
            print(a["case_id"], sha(p.encode()), e.get("sha256", "") if e else "")
        print(f"prepared={len(prepared)}; no inference run")
        return
    if not args.model_file.is_file() or not args.server_binary.is_file():
        raise SystemExit("model file or local llama-server binary is missing")
    model_sha = sha_file(args.model_file)
    server_sha = sha_file(args.server_binary)
    version = subprocess.run(
        [str(args.server_binary), "--version"],
        capture_output=True,
        text=True,
        check=True,
    ).stderr.splitlines()[0]
    base = f"http://127.0.0.1:{args.port}"
    proc = subprocess.Popen(
        [
            str(args.server_binary),
            "--model",
            str(args.model_file),
            "--host",
            "127.0.0.1",
            "--port",
            str(args.port),
            "--ctx-size",
            "8192",
            "--threads",
            "6",
            "--n-gpu-layers",
            "0",
            "--no-webui",
            "--reasoning",
            "off",
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    failed_runs = 0
    try:
        wait_ready(base, proc)
        for a, r, p, e in prepared:
            rid = str(uuid.uuid4())
            answer = ""
            code = 0
            err = None
            try:
                answer = ask(base, p)
            except (
                URLError,
                TimeoutError,
                ConnectionError,
                json.JSONDecodeError,
                KeyError,
                TypeError,
            ) as ex:
                code = 1
                err = "Local HTTP inference failed: " + type(ex).__name__
            if code == 0 and not answer:
                code = 1
                err = "Local HTTP inference returned an empty answer."
            failed_runs += int(code != 0)
            answer = re.sub(r"\x1b\[[0-?]*[ -/]*[@-~]", "", answer)
            answer = re.sub(
                r"(?i)/(?:Users|home)/[^\s`]+", "[local path omitted]", answer
            )
            answer = re.sub(r"/private/tmp/[^\s`]+", "[temporary path omitted]", answer)
            answer = "".join(ch for ch in answer if ch in "\n\t" or ord(ch) >= 32)
            rec = {
                "schema": "curriculum-evaluation-remediation-run.v1",
                "cohort": cohort,
                "run_id": rid,
                "original_run_id": r["run_id"],
                "case_id": r["case_id"],
                "blind_alias": str(uuid.uuid4()),
                "source_commit": r["source_commit"],
                "client_type": "http-local",
                "client_label": "llama.cpp llama-server OpenAI-compatible loopback client",
                "model_or_human_id": "Qwen3-4B Q4_K_M; GGUF sha256:" + model_sha,
                "model_family_licence": "Qwen3; Apache-2.0",
                "model_repository": "Qwen/Qwen3-4B-GGUF",
                "model_repository_revision": "bc640142c66e1fdd12af0bd68f40445458f3869b",
                "inference_engine_version": version,
                "inference_engine_binary_sha256": server_sha,
                "transport": "HTTP POST to 127.0.0.1; no remote endpoint",
                "prompt_sha256": sha(p.encode()),
                "answer_sha256": sha(answer.encode()),
                "evidence_receipt": e,
                "source_receipts": r.get("source_receipts", []),
                "answer": answer,
                "client_exit_code": code,
                "client_error_excerpt": err,
                "timestamp_utc": datetime.now(UTC).isoformat(),
            }
            with args.output.open("a") as f:
                f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(f"{rec['case_id']} exit={code}", flush=True)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
            proc.wait()
    output_path = args.output.resolve()
    out_label = (
        output_path.relative_to(ROOT).as_posix()
        if output_path.is_relative_to(ROOT)
        else "external scratch output"
    )
    print(
        f"remediation_runs={len(prepared)} output={out_label}; started local server stopped; failures={failed_runs}"
    )
    if failed_runs:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
