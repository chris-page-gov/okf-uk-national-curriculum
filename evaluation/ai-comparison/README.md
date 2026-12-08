# Local AI comparison check

Gemma 4 12B Instruct repeated all three conditions and scored 12/15, 12/15 and 14/15. [Gemma comparison, marks and replay](gemma-comparison.md)

On 8 December 2026 the installed Ollama 0.40.21 client ran five cases against Qwen2.5 1.5B, quantisation Q4_K_M. Each request supplied short evidence cards from the comparison. Three factual criteria per case gave a maximum of 15 marks. The first run scored **6/15**, with no case answering all three parts. One revised prompt per case scored **9/15**, with the KS1 computing case answering all three parts.

| Case | Initial | Retest | Main issue |
| --- | ---: | ---: | --- |
| OECD editions | 0/3 | 2/3 | The model first called both editions final. The retest distinguished the counts but omitted the draft date. |
| KS1 descriptor and example | 2/3 | 3/3 | The retest correctly identified the example as non-statutory and independent pupil operation as unnecessary. |
| Inference and absence | 2/3 | 1/3 | The model attributed a suggested use of AI to the curriculum. On retest it also misread an empty list of confirmed absences. |
| School and university studies | 0/3 | 1/3 | The initial answer contained only a source letter. The retest made an unsupported claim about long-term transfer to school pupils. |
| Proposal status | 2/3 | 2/3 | The retest corrected attribution of statutory authority but omitted the independent pupil action. |

The first server attempt listed the model but returned HTTP 500 when the inference backend could not initialise its command queue in the sandbox. A host-permitted loopback server using the same installed weights produced all ten answers with cloud access disabled. The tag was `qwen2.5:1.5b` and the Ollama manifest digest was `65ec06548149b04c096a120e4a6da9d4017ea809c91734ea5631e89f96ddc57b`.

The assessor selected the evidence and scored the outputs after reading them. Each mark requires an accurate statement without a contradictory claim on that criterion. Cross-references and formatting were not separately scored. The retest used the first answers to identify prompt weaknesses, then asked for labelled subanswers and clarified the publication or editorial status where relevant. It measures response to that support. It provides no independent estimate of performance on unseen questions.

This local model received the supplied records directly. The exercise tested interpretation of bounded evidence rather than autonomous evidence retrieval, live Explorer navigation or MCP transport. It involved no human participants. Reported scores are descriptive for these five cases and this model version.

## Reproduce the calls

[Evidence cards and exact prompts](cases.json) record the system message, inference options, model digest and SHA-256 of each input file at case preparation. [First responses](observed.jsonl), [retest responses](retest.jsonl) and [per-criterion marks](marks.json) are retained separately. The responses include the exact generated text and the API’s completion and token metadata. The opaque continuation context is omitted.

With a local Ollama server running and the matching model already installed, run the following from the repository root. The command prints JSON Lines to standard output. Append `--case inference` or `--case inference-retest` for a single case. Use `--port` to select a different loopback port. The script checks the installed manifest before calling the model.

```sh
python3 evaluation/ai-comparison/replay.py
```

## Second model with typed evidence

Qwen3 4B answered the five original questions using typed fields from the producer. It scored **14/15**, with four of five cases meeting all three original criteria. It distinguished the two OECD editions, kept the school and undergraduate results separate, and identified Chris Page’s proposal as independent. On the art and design case it correctly rejected both a statutory AI requirement and a claim of absence. It did not identify the analyst as the author of the suggested activity, earning two of the three marks.

The original rubric measures three specified facts per question. Some wording still needs care. The KS1 answer initially identifies a draft, then calls its statement statutory without repeating the draft qualification. The proposal answer refers to “early years English”, which is imprecise for KS1. Both details remain visible in the [full responses](typed-observed.jsonl) and [marks](typed-marks.json).

The second run used the existing local Qwen3-4B-Q4_K_M GGUF through a CPU-only llama.cpp server. It kept the five questions and marking criteria and changed the model, runtime, evidence presentation and client instructions. These changes prevent attribution of the higher score to a single cause. This was an author-scored, supplied-evidence exercise with the same five cases. It provides no human acceptance or blind generalisation evidence.

[Typed cases](typed-cases.json) retain the records the second model received. The [client](typed_client.py) builds the exact HTTP request for each one. It copies the producer’s descriptor status, editorial interpretation, coverage limits, study methods, findings, limitations, proposal authority and activity into separate fields. The [receipt](receipt.json) binds the retained files, model and marks. For replay, start a loopback llama.cpp server with the indicated model and alias, then run `python3 -B evaluation/ai-comparison/typed_client.py --port PORT`.

Run the deterministic acceptance check from the repository root. It needs Python and the existing producer export. It checks the evidence field selections against the export, each revised question against its original, retained file hashes, typed request hashes, completed responses, marking criteria and additive scores.

```sh
python3 -B evaluation/ai-comparison/check.py
```
