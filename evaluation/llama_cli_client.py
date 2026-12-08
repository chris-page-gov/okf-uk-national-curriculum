"""One-shot adapter for a CPU-only llama.cpp build and local GGUF model."""
from __future__ import annotations

import os
import subprocess
import sys

binary = os.environ.get("CURRICULUM_LLAMA_CLI")
model = os.environ.get("CURRICULUM_GGUF_PATH")
if not binary or not model:
    raise SystemExit("Set CURRICULUM_LLAMA_CLI and CURRICULUM_GGUF_PATH to local files")

prompt = sys.stdin.read()
command = [
    binary, "--model", model, "--prompt", prompt, "--ctx-size", "4096",
    "--predict", "320", "--threads", "4", "--device", "none",
    "--temp", "0.1", "--top-p", "0.9", "--simple-io", "--no-display-prompt",
]
result = subprocess.run(command, text=True, capture_output=True, check=False)
if result.returncode:
    sys.stderr.write("CPU-only llama.cpp client returned a non-zero status; see the trial receipt.\n")
    raise SystemExit(result.returncode)
output = result.stdout
prompt_marker = output.find("\n[ Prompt:")
if prompt_marker >= 0:
    prompt_start = output.rfind("\n> ", 0, prompt_marker)
    displayed = output[prompt_start + 3:prompt_marker] if prompt_start >= 0 else output[:prompt_marker]
    truncation = displayed.find("(truncated)")
    if truncation >= 0:
        line_end = displayed.find("\n", truncation)
        output = displayed[line_end + 1:] if line_end >= 0 else ""
    elif prompt in displayed:
        output = displayed[displayed.find(prompt) + len(prompt):]
    else:
        sys.stderr.write("Could not separate llama.cpp answer from its console transcript.\n")
        raise SystemExit(4)
print(output.strip())
