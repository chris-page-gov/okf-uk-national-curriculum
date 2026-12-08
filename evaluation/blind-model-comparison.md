# Five local models on the same 84 curriculum questions

Qwen3 4B, Qwen3.5-9B and Gemma 4 26B A4B Instruct each answered the same 84 user prompts and source excerpts as Gemma 12B and Qwen2.5. Each of the 28 personas has one discovery, one application and one correction question. Open any persona walkthrough to compare exact answers, criterion marks, critical flags and a recommendation. [Walkthroughs](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html) · [Text edition](case-comparisons.md)

## Results

| Client and condition | Points /504 | Flagged /84 | Full and clear /84 |
| --- | ---: | ---: | ---: |
| Qwen2.5 1.5B | 234 | 28 | 5 |
| Gemma 4 12B Instruct | 287 | 16 | 3 |
| Qwen3 4B | 264 | 23 | 3 |
| Qwen3.5-9B | 325 | 14 | 11 |
| Gemma 4 26B A4B Instruct | 254 | 18 | 1 |
| Qwen3 4B with an earlier answer | 336 | 11 | 13 |
| Qwen3 with 22 follow-ups substituted | 343 | 15 | 15 |

The first five rows are independent first answers. The last two rows report the historical Qwen3 revision trials. Its blind first answer beat its historical revision on 13 questions, tied on 24 and scored lower on 47. Both used the same GGUF weights. Instructions, runtime and grading sessions differed. The historical Qwen trials retain their author-side marks. Each of the three criteria earns 0–2 points with unit weight. Full and clear means 6/6 with no critical flags. [Machine-readable scores and paired counts](../validation/blind-models.json)

| Blind client | Discovery /168 | Application /168 | Correction /168 | Higher / tied / lower than Gemma 12B |
| --- | ---: | ---: | ---: | --- |
| Qwen3 4B | 87 | 81 | 96 | 19 / 27 / 38 |
| Qwen3.5-9B | 108 | 100 | 117 | 33 / 34 / 17 |
| Gemma 4 26B A4B Instruct | 82 | 75 | 97 | 14 / 34 / 36 |

## Recommendations

- **Use Qwen3.5-9B for a first draft that someone will check.** It earned the highest blind total and had the fewest flagged answers. It kept both draft status badges and rejected an unsupported 2028 start date. Qwen3 4B advised removing “draft” and asserted the date. Generate badges from the status field and attach an authoritative source to any implementation date. [Assessment product walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-COR) · [Headteacher walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-COR)
- **Keep Gemma 12B as the stronger tested Gemma baseline for this task.** Gemma 26B beat it on 14 questions, tied on 34 and scored lower on 36. The larger model gave a complete correction for a governor but sometimes stopped at the limits of the excerpt. All three new answers missed part of the accessible-export review. Test the rendered export with the intended users. [Governor correction](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-COR) · [Accessible export](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-APP)
- **Use the reviewed answer for a recognised question.** In the separate open-book trial the Qwen3 4B selector chose the right record on 89/90 questions. Exact question and constituent matching recovered the remaining record. All 90 delivered answers matched the editorial text. For new questions, retrieve the original literal before quoting it. Two models lost a critical check on the Year 5 quotation despite earning 5/6. [Delivery receipts](../validation/grounded-client.json) · [Subject editor walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-APP)
- **Keep safeguarding procedures outside curriculum inference.** Both Qwens drew unsupported conclusions about intervention. Gemma 26B stayed closer to the descriptor but omitted the school route. Give the curriculum source and direct individual concerns to the school’s established procedure. [Safeguarding walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-DIS)

The walkthrough recommendation prefers a first answer that cleared the critical checks, then compares points across all five blind runs. Ties are shown. Some flags record missing safeguards, including draft status, attribution or version pinning. Read the individual criterion notes before reusing an answer.

## Reproduce the trial

Each request used one fresh user message with the frozen excerpt. The client withheld role labels, previous answers, worked answers and marks. The source is pinned at `bbeadfe17683104f1cefe6bbd226fbb6de5a6870`. All three ran locally through Ollama 0.40.21 on a 36 GiB Apple M4 Max, using Q4_K_M weights, a 4,096-token context, 320 output tokens, seed 42, temperature 0.1 and top-p 0.9. Other sampler and chat-template defaults are package-specific. [Model manifests, layer hashes and defaults](blind-model-weights.json) · [Observed answers](blind-model-runs.jsonl)

Median response time on this Mac was 1.63 seconds for Qwen3 4B, 4.21 seconds for Qwen3.5-9B and 2.00 seconds for Gemma 26B. Qwen3.5 reached the 320-token cap on three answers. Each was marked as returned. The other 249 responses stopped normally. Timing covers this single local run, including model loading on the first call. Peak resident memory was not measured. [Per-model runtime and stop counts](../validation/blind-models.json)

The registry tag `qwen3:4b` contained Thinking-2507. Those diagnostic calls were excluded. The scored run used the original historical Qwen3 GGUF, SHA-256 `7485fe6f11af29433bc51cab58009521f205840f5b4ae3a32fa7f92e8534fdf5`. For this model the client supplied Qwen’s non-thinking template to Ollama’s raw generation endpoint. All 84 rendered strings matched the publisher’s template. The other two used the chat endpoint with thinking disabled. [Original Qwen3 weights](https://huggingface.co/Qwen/Qwen3-4B-GGUF/blob/bc640142c66e1fdd12af0bd68f40445458f3869b/Qwen3-4B-Q4_K_M.gguf) · [Pinned Qwen tokenizer](https://huggingface.co/Qwen/Qwen3-4B/blob/1cfa9a7208912126459214e8b04321603b3df60c/tokenizer_config.json) · [Replay client](blind_model_client.py)

GPT-6.2 Astra (Ultra reasoning) and GPT-6.2 Sol (Medium reasoning) marked independently. They agreed on 676/756 criterion marks, 244/252 critical-flag sets and every decision for 180/252 answers. A separate GPT-6.2 Sol session (Medium reasoning) adjudicated the other 72. The records retain both initial judgements and preserve model spelling and incomplete endings. These fixed-prompt results measure task completion against the existing rubric. Some marks require facts or actions absent from the excerpt. Formative judgements by practitioners and learners remain outstanding. [Marking records](blind-model-assessments.jsonl) · [Rubric](persona-cases.json)

Use `make check` for offline verification. To repeat inference, start a loopback Ollama server, install the pinned packages and import the original Qwen3 file with the model file below. Keep fresh output separate from the published receipts.

```text
FROM /path/to/Qwen3-4B-Q4_K_M.gguf
PARAMETER repeat_penalty 1
PARAMETER top_k 20
PARAMETER stop <|im_end|>
PARAMETER stop <|im_start|>
```

```sh
export OLLAMA_HOST=127.0.0.1:19349
ollama create curriculum-qwen3:4b-q4_k_m -f Modelfile
ollama pull qwen3.5:9b-q4_K_M
ollama pull gemma4:26b-a4b-it-q4_K_M
for arm in qwen3-4b qwen35-9b gemma4-26b
do
  python3 evaluation/blind_model_client.py "$arm" --port 19349 > "/tmp/$arm-replay.jsonl"
done
```
