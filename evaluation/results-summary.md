# Trial results

Four hosted products also answered the 84 questions. Compare points, flagged answers, full and clear answers, and task-level results across all nine first-answer trials. [Hosted and local comparison](hosted/comparison.md)

Qwen3 4B, Qwen3.5-9B and Gemma 4 26B A4B Instruct have since answered all 84 matching blind prompts. Qwen3 4B scored 264/504 with 23 flagged answers. Qwen3.5-9B scored 325/504 with 14 flagged answers. Gemma 4 26B A4B Instruct scored 254/504 with 18 flagged answers. [Matched first answers, marks and recommendations](blind-model-comparison.md)

## Historical Qwen and Gemma 12B trials

Three local models answered the 84 constituent questions across 28 roles. Qwen2.5 and Gemma saw matching blind prompts. Qwen3 revised earlier answers. Codex marked the historical Qwen responses. Two separate AI reviewers marked Gemma and a third adjudicated disagreements. Human participant testing remains open. [Gemma comparison and recommendations](gemma-personas.md) · [Qwen replay checks](../validation/evaluation-trials.json) · [Marked answers by question](case-comparisons.md)

| Trial | Answers | Unweighted points | Answers with a critical flag | Answers meeting all three criteria and clearing the flags |
| --- | ---: | ---: | ---: | ---: |
| Qwen2.5 1.5B | 84 | 234/504 | 28 | 5 |
| Gemma 4 12B Instruct | 84 | 287/504 | 16 | 3 |
| Qwen3 4B | 84 | 336/504 | 11 | 13 |
| Qwen3 with the 22 follow-up answers substituted | 84 | 343/504 | 15 | 15 |

## Full second-model review and revision

The first 21 Qwen2.5 answers retained their earlier author-side marks of 56/126. The remaining 63 earned 178/378. Qwen3 then received the earlier answer, the question and its pinned source excerpt. Its instructions asked it to revise the answer. The change of model, client and instructions means the score difference cannot be attributed to any one of them. The model ran locally over HTTP through llama.cpp. The model was Qwen/Qwen3-4B-GGUF, Q4_K_M, Apache-2.0, SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`. [Observed answers and model identity](remediation-runs.jsonl) · [Individual judgements](remediation-assessments.jsonl)

Across the 252 criteria, 65 previously incomplete criteria reached full marks and seven previously complete criteria lost marks. After the first Qwen3 pass, 110 individual criteria fell short of full marks. Two previously clear answers acquired an issue. The totals in the table add the three 0–2 marks per answer. Each case also has a weighted score and separate critical checks.

The follow-up covered all 11 flagged Qwen3 answers and 11 further cases selected for recurring evidence gaps. The model saw its previous answer, the task and the same pinned excerpt. The rubric and worked answer were withheld. These 22 replies earned 77/132, up from 70/132 on the same cases. Two cleared all criteria and flags. The other 20 retained an issue. In the final joined set, 69 of 84 answers had an unmet criterion or a critical flag. [Follow-up answers](follow-up-runs.jsonl) · [Follow-up judgements](follow-up-assessments.jsonl)

The final 15 flagged answers had 18 flag instances. Five responses gained a flag during follow-up and one previously flagged response cleared its flags. One assessment-product answer still advised removing “draft” from statutory badges. A developer answer treated an empty inverse query as proof that content was absent. A safeguarding answer used curriculum content to justify an individual intervention. The comparisons show the source, the exact responses and the marks for each question. [Case comparisons](case-comparisons.md)

## Source-linked answers for known questions

In a separate open-book trial, Qwen3 selected a catalogue entry for each of the 90 walkthrough questions. It selected 89 identifiers correctly. It misspelt the identifier for the data steward’s correction task. The client recovered the unique entry matching the full question and constituent, then read the source-linked editorial answer over stdio MCP. All 90 displayed answers matched the authored text and cited evidence. This measures selection and faithful delivery. The free-form trial scores above measure a different task. [Model selections, delivered answers and citations](../validation/grounded-client.json)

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
