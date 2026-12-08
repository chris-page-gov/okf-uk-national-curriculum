# Gemma and Qwen across the 84 persona questions

On 8 December 2026, Gemma 4 12B Instruct earned **287/504** on 84 questions spanning 28 personas. Sixteen answers triggered a critical flag. Three earned full marks and cleared the flags. Each walkthrough shows the observed answers, marks, evidence and a recommendation. [Open the walkthroughs](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html) · [All answers and marks in reading order](case-comparisons.md)

## Results

| Model and task | Points /504 | Weighted /504 | Flagged /84 | Full and clear /84 |
| --- | ---: | ---: | ---: | ---: |
| Qwen2.5 1.5B, first answer | 234 | 234 | 28 | 5 |
| Gemma 4 12B Instruct, first answer | 287 | 287 | 16 | 3 |
| Qwen3 4B, revision | 336 | 336 | 11 | 13 |
| Qwen3 with 22 targeted revisions substituted | 343 | 343 | 15 | 15 |

Each question has three equally weighted criteria worth 0–2 points. “Full and clear” means 6/6 with no critical flag. Flags include specified omissions. Each row covers the same 84 questions. [Rubric and critical checks](persona-cases.json) · [Verified totals](../validation/gemma-personas.json)

Against Qwen2.5, Gemma earned 53 more points with 12 fewer flagged answers. It scored higher on 40 questions, tied on 21 and lower on 23. Against Qwen3 revisions the counts were 18 higher, 24 tied and 42 lower. Substituting the 22 follow-ups gives 19 higher, 20 tied and 45 lower.

| Task (28 questions each) | Qwen2.5 first answer /168 | Qwen3 revision /168 | Gemma first answer /168 | Gemma flagged |
| --- | ---: | ---: | ---: | ---: |
| Discovery | 72 | 112 | 96 | 5 |
| Application | 93 | 118 | 89 | 5 |
| Correction | 69 | 106 | 102 | 6 |

## What to use for each kind of answer

- **Known questions.** Use the reviewed answer through MCP. In a separate trial Qwen3 selected 89/90 correct identifiers. Matching the full question and constituent recovered the remaining entry. All 90 answers matched the editorial text and cited their sources. [Delivery receipts](../validation/grounded-client.json)
- **Legal status and attribution.** Generate draft badges and attribution from typed source fields. Gemma advised removing “draft” from both badges. It distinguished OGL data from MIT scripts yet omitted the draft warning. [Assessment product walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-COR) · [Rights and attribution walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-DIS)
- **Queries and quotations.** Execute queries on the pinned graph. Gemma used the wrong predicate in one answer and corrected it in another. Retrieve original literals before quoting. The Year 5 excerpt stops before the descriptor wording. [Failed query](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-DIS) · [Successful correction](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-COR) · [Probability source packet](trial-evidence/P-SUBJECT_EDITOR-COR.txt)
- **Safeguarding and accessibility.** Signpost individual concerns to the school’s safeguarding procedure. Test accessibility on the rendered screen. Gemma described curriculum metadata but omitted these actions. [Safeguarding disclosure](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-COR) · [Accessible export](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-APP)

## Follow-up trials proposed in the Gemma 12B study

The three trials proposed below have now been run on all 84 prompts. [Matched answers and updated recommendations](blind-model-comparison.md)

**Run Qwen3 4B on the same first-answer prompts.** Qwen3 saw Qwen2.5’s answers. Test both conditions for each model to distinguish revision from first-answer performance. Record marks, elapsed time and peak memory.

**Try Qwen3.5-9B** as a nearer-sized cross-family comparison. Test whether it distinguishes missing evidence from missing curriculum content. Pin quantisation, chat template and thinking mode. [Qwen model card](https://huggingface.co/Qwen/Qwen3.5-9B)

**Try Gemma 4 26B A4B Instruct** to test scale within the family. Its mixture-of-experts architecture activates about 3.8 billion parameters per token. Measure resident memory and latency on the same machine. [Google model card](https://huggingface.co/google/gemma-4-26B-A4B-it)

For new questions, hold back unseen paraphrases and annotate which rubric facts each packet supplies. Some prudent abstentions scored poorly for task completion. Repeat critical cases across seeds. Educator and learner trials are still needed to measure usefulness.

## Reproduce the trial

Each independent request replayed the exact visible Qwen2.5 prompt and pinned excerpts, in case-file order. The client withheld the role label, rubric, worked answer and earlier answers. Qwen3 revised earlier answers, with a further 22 difficult cases selected for follow-up.

Gemma ran locally with Metal on an M4 Max with 36 GiB unified memory. Ollama 0.40.21 used tag `gemma4:12b-it-q4_K_M`, manifest SHA-256 `6114515d63c17436a7c0417d82820ac65ad643e2806c5a3c89cb62846436ed0b`, temperature 0.1, top-p 0.9, seed 42, context 4,096 and output limit 320 tokens. Thinking was disabled. All 84 responses stopped normally. Qwen2.5 used llama.cpp. [Client and inference options](gemma_persona_client.py) · [Unedited answers and original prompt bindings](gemma-persona-runs.jsonl)

Two separate GPT-6.2 Astra reviewers (Ultra and Medium reasoning) agreed on 225/252 criterion marks, 78/84 flag sets and all decisions for 58/84 cases. A third reviewer, GPT-6.2 Sol with Medium reasoning, adjudicated the other 26. Both original marks are preserved. Qwen scores retain their historical author-side marking. [Assessments](gemma-persona-assessments.jsonl) · [Marking scheme](../docs/evaluation.md#grading-and-reporting)

The offline check verifies prompt and source hashes, joins, marks and totals. To repeat inference, start a loopback Ollama server with the pinned model and save the new observations separately.

```sh
uv run --locked python scripts/check_gemma_personas.py
python3 evaluation/gemma_persona_client.py --port 19348 > /tmp/gemma-persona-replay.jsonl
```
