# Hosted clients on the 84 frozen curriculum questions

The experiment compares the everyday answers a reader receives from four subscription products with the five published local first-answer trials. Each of the 28 personas contributes one discovery, one application and one correction question. The unit of analysis is one independent first answer to one frozen user message. [Original comparison](../blind-model-comparison.md) · [Case-specific rubric](../persona-cases.json)

## Inputs and trial conditions

Reconstruct the 84 user strings with `evaluation/gemma_persona_client.py` and verify their SHA-256 values against the original receipts. Send the question and its pinned excerpt together. Withhold the case ID, role label, worked answer, rubric, grades and earlier model answers. Use a fresh session for every question. Retain the first completed answer, including an abstention, refusal or truncated response. Log authentication or transport failures separately. After a failure, check whether a response was already delivered before retrying. [Gemma 12B receipts](../gemma-persona-runs.jsonl)

| Product | Intended economical condition | Evidence to retain |
| --- | --- | --- |
| Claude | Haiku with low effort, Pro subscription | Resolved model and client, successful response and tool-use status |
| Google Gemini | 4 Hydrogen, low thinking, Gemini web app | Visible mode, temporary chat and rendered response |
| Microsoft 365 Copilot | Quick response, personal account | Temporary chat, rendered response and the product’s response-mode label |
| Codex | GPT-6 Luna, low reasoning, ChatGPT subscription | Session model, effort, successful final message and tool-use status |

Use public curriculum evidence only. Both browser products can apply their own instructions, formatting and routing. Record any visible outside source use. Gemini’s Low setting was checked in the picker at setup and its Hydrogen label was checked in each temporary chat. Copilot displayed “Used Quick response” on each recorded reply. The advertised Copilot mode identifies the product experience. The underlying model version is undisclosed. The historical local clients used a fixed output cap and sampling parameters. The hosted products expose different controls, so response length and cost per token are unsuitable as matched comparisons. For Gemini and Microsoft 365 Copilot, capture the visible response directly from its own conversation. Bind the displayed user message to the frozen case, retaining the exact edits needed to reproduce the displayed version. The comparison tolerates trailing whitespace, non-breaking spaces and, in Copilot, explicit break markers on otherwise blank lines and the display of a quoted greater-than sign as the literal text `&gt;`. The product controls the final tokenisation. Capture hyperlink destinations separately from the rendered text.

An initial capture using the products’ Copy controls returned identical text for 23 of the first 41 browser pairs. The clipboard could still contain the other product’s answer. The entire 82-answer pilot was excluded before scoring or comparing the products. Both web clients started again with direct capture. The Codex and Claude CLI receipts use their own successful final-response events.

## Replay a question

Export all 84 messages with `python3 evaluation/hosted/packets.py`. For a single case, redirect the exact message bytes to a file.

```sh
python3 evaluation/hosted/packets.py --case P-HEADTEACHER-COR > /tmp/curriculum-prompt.txt
```

Send only the file contents to a fresh chat. On the web, record the displayed user message and rendered response in the same conversation before moving to the next case. The observed CLI versions were Codex CLI 0.169.0 and Claude Code 2.1.278. For Codex, start a fresh read-only `codex exec` session with the pinned model, effort and an empty working directory. For Claude, use a fresh Claude Code print invocation with the recorded model and effort, disabled tools and no API key. Record runtime events and reject tool use or a model substitution. Keep private account and chat identifiers outside any public receipt.

## Marking and analysis

Mask the client identity when marking. Award 0 for an absent or incorrect criterion, 1 for partial support and 2 for a complete, accurate response. Apply each question’s original weights and flag definitions, including any required omissions. Keep the reason for each mark and retain initial and adjudicated decisions. Record exact quotations, numbers, dates, relationships and claims against the pinned source when they determine a mark. An appropriate abstention may still leave a task criterion unmet.

Report points out of 504, answers with one or more flags, and answers earning 6/6 with no flags. Show paired wins, ties and losses on identical case IDs, separate task-type totals, and recommend a checked answer for each walkthrough. For the case recommendation, prefer answers that pass every critical check and then the highest additive score. Name every tied client. Report coverage before comparing totals. Report a client-managed mode under its observed label. Preserve the historical Qwen revision as a separate condition. Scores describe these 84 prompts on one run. Practitioner and learner evidence requires participant trials.

## Checking the reviewers

The two local reviewers are Qwen3.5-9B and Gemma 4 26B A4B Instruct at the previously verified Q4_K_M package digests. Each sees only the case, its three criteria and flags, the frozen evidence, the editorial example and an anonymous candidate answer. A control set contains one previously adjudicated answer per persona. In persona order, rotate the task type every persona and rotate the source model every three personas. The control scores quantify how far an automated review can depart from the earlier panel. An independent senior review covers every hosted answer, including cases where the local reviewers agree. The local reviewers receive the visible answer text. The senior reviewer also checks separately captured hyperlink destinations when they affect source use. The two web clients supplied four such links in total. The identity of each answer stays hidden while it is marked. Human review remains open.

To repeat a local marking pass, provide a loopback Ollama server with the pinned package in `evaluation/blind-model-weights.json`. The command below sends only the case material and answer to that server. The output retains the model digest and request hash. The initial output cap is 750 tokens. An incomplete judgement can be retried at 1,800 tokens and then with bounded explanation fields at 900 tokens. Preserve previous completed judgements when resuming.

```sh
python3 evaluation/hosted/mark.py qwen evaluation/hosted/answers.jsonl /tmp/qwen-curriculum-marks.jsonl --port 11434
python3 evaluation/hosted/mark.py gemma evaluation/hosted/answers.jsonl /tmp/gemma-curriculum-marks.jsonl --port 11434
```

Run `python3 scripts/hosted_comparison.py` in the producer environment to verify the published records, marks, historical controls and paired comparisons. This check uses the saved evidence and requires no model subscriptions.
