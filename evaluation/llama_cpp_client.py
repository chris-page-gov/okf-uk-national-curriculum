"""CPU-only text client for a locally stored GGUF model used by the harness."""
from __future__ import annotations

import os
import sys
import ctypes
import llama_cpp as llama_cpp_module
from llama_cpp import Llama

model_path = os.environ.get("CURRICULUM_GGUF_PATH")
if not model_path:
    raise SystemExit("Set CURRICULUM_GGUF_PATH to a local GGUF file")

prompt = sys.stdin.read()
if os.environ.get("LLAMA_CPP_CPU_ONLY") == "1":
    # llama.cpp's `--device none` equivalent: pass a non-NULL, empty,
    # null-terminated device list so Metal is not selected by default.
    _no_devices = (ctypes.c_void_p * 1)()
    _default_params = llama_cpp_module.llama_model_default_params

    def _cpu_params():
        params = _default_params()
        params.devices = ctypes.cast(_no_devices, ctypes.POINTER(ctypes.c_void_p))
        return params

    llama_cpp_module.llama_model_default_params = _cpu_params
model = Llama(model_path=model_path, n_ctx=2048, n_threads=4, n_gpu_layers=0, verbose=False)
result = model.create_chat_completion(
    messages=[{"role": "user", "content": prompt}],
    temperature=0.1,
    top_p=0.9,
    max_tokens=320,
)
print(result["choices"][0]["message"]["content"])
