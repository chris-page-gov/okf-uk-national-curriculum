# Trial results

The local Qwen client returned an answer for **all 84 constituent tasks** across 28 roles. Each role has a discovery, application and correction question. An author-side review scored 21 selected answers. Together those answers earned 56 of 126 unweighted points, and nine had at least one critical failure. The selection was purposive. Human trials and independent marking remain open. [Application and correction cases](extension-summary.md) · [Replayed prompts, source hashes and marks](../validation/evaluation-trials.json)

## Completed local client batch

On 8 December 2026, the local CPU-only `llama.cpp` client completed one blinded,
shuffled discovery task for each of the 28 represented role viewpoints: **28 of
28 responses returned**, with no missing answer in that batch. The model was
Qwen2.5 1.5B Instruct, Q4_K_M quantisation, GGUF SHA-256
`183715c435899236895da3869489cc30ac241476b4971a20285b1a462818a5b4`; the
Ollama manifest SHA-256 was
`f2b0a490f661d58f20c4b98e5797ecf55e6e96293a88b71e96e7cc389f658f7e`. It ran
locally through a CPU-only llama.cpp build at commit
`aa16847d7c49c1094d076dc8e1cdd2413b485a98`, with Metal disabled and no remote
endpoint. Each answer receipt stores the pinned curriculum source commit,
source-file hashes, evidence-excerpt hash, and prompt hash. Raw model responses
are in `evaluation/runs.jsonl`; excerpt text and citations are in
`evaluation/trial-evidence/`.

This was one discovery task per role, not three tasks per role. It tests the
prepared corpus and harness across the full role list, but it is not a
representative model-performance estimate.

## Purposive response review

Twelve responses were selected to inspect draft-status, licensing, multilingual,
accessibility, safeguarding and graph-direction boundaries. The same Codex
session reviewed those responses against the case-specific rubrics: **27 of 72
possible points**, with a failure check on 5 of 12 responses (7 defined checks in total).
This is an author-side formative review, not an independent or blind second
grader result. The reviewed cases and criterion scores are in
`evaluation/grades.jsonl`.

The sample exposed important errors: the model said a draft statutory badge
could be shown as current law, recommended the unasserted `hasScheme` inverse as
a corrected query, and invented `hasSchemeOf` while interpreting the bad query
as evidence of absent curriculum data. A further answer framed a curriculum
safeguarding descriptor as supporting an individual pupil intervention, and a
multilingual answer conflated phonemes with graphemes/examples. These failures
are reported separately; aggregate scores must not obscure them.

The six existing-Codex baseline answers were also marked by the same session:
18/18 criteria. That self-score is not independent evidence and is not
comparable with the Qwen sample review.

## Reconciliation of failure-check numbers

The replay found four grade records that referred to an index outside their published list. Three application or correction notes identified a specific diagnostic check. Their index is 3 in the published list. The discovery assessment-product grade already contained both defined checks, so its undefined third index was excluded. Each amended row retains its original numbers. The additive marks and the number of flagged answers are unchanged.

## Failed local client attempts

Apple Foundation Models reported `SystemLanguageModel.default.availability` as
`available` on macOS 27.2.1, but generation failed with
`ModelManagerServices.ModelManagerError` code 1008. Ollama's Metal runner failed
to initialise a command queue; attempts to force CPU through Ollama and an
initial `llama-cpp-python` build also failed. Those empty responses and concise
sanitised error receipts remain in `evaluation/runs.jsonl`; they are not counted
as model answers. A direct CPU-only llama.cpp build succeeded and produced the
28-response batch above.

There are no human participant responses, no independent grades and no
classroom observations. Persona labels represent intended task viewpoints only.
