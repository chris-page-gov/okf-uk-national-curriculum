# Persona evaluation plan

This is an owner-run, exploratory evaluation of question answering over the draft
national curriculum in England (2028). It is not evidence of teacher, pupil,
school or stakeholder participation. The 28 personas are task-design viewpoints
only. No curriculum advice should be inferred from these trials.

## Pinned evidence

Cases are grounded in the immutable upstream snapshot at commit
`bbeadfe17683104f1cefe6bbd226fbb6de5a6870`. The upstream repository says that
this is a consultation draft, its content and identifiers may change, and schools
should continue with the current statutory curriculum until final publication
and confirmation of effect. Identifiers are names and do not resolve during the
draft. Every recorded answer includes SHA-256 receipts for its cited source
files. `evaluation/cases.json` holds source locations, supporting facts,
expected answer criteria and known failure modes; use `evaluation/source-lock.json`
to confirm source bytes.

| Source | SHA-256 |
|---|---|
| `README.md` | `9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1` |
| `docs/user-guide/sparql-examples.md` | `cd229f22a59ac6ae8b441599dc98ac090688c5fc009f2855de846a738615e5be` |
| `docs/user-guide/data-model.md` | `e26e43676573333f6df5d8f974509522b88abc7908de9fd6069ff22c858939e6` |
| `data/natcurric-2028/curriculum.ttl` | `44477b2fb4013804c158c6d603d2eb72341431dba364797583024bacdb225852` |

The source lock pins all 37 upstream Turtle files plus every documentation and
licence file cited by the cases. Each recorded response carries digests for its
own evidence paths. The first three table entries are documentation receipts;
the Turtle receipt pins the concrete graph snapshot. A receipt proves which
bytes were referenced, not that an answer is correct. For a queryable local
graph, point `--source-root` at the full snapshot and use a local RDF client
such as the upstream documented Python/RDFLib workflow or Apache Jena `arq`.

## Coverage and task design

The original six tasks remain as a compact baseline. The expanded inventory
contains 28 role viewpoints, each with linked discovery, application and
correction questions (84 tasks). It covers pupils in Key Stages 1–4, parents and
carers, home educators, SEND and accessibility staff, EAL/languages teachers,
governors, ITT trainees and mentors, school and trust leaders, local authorities,
assessment teams, publishers, policy officials, researchers, subject editors,
developers, AI integrators, IT administrators, safeguarding leads and rights
and data stewards. [Persona inventory](../evaluation/persona-inventory.json)
links every story to its questions, markable checks, negative controls and
source locators. These are task-design viewpoints only; the role labels do not
indicate observed participation.

The checks cover retrieval, directionality, draft status, source versioning,
temporal boundaries, licence attribution, access and safeguarding limits, and
unsupported inferences. Each answer criterion is case-specific and observable;
case evidence paths are checksum-pinned in `evaluation/source-lock.json`.

Run a blinded, shuffled set for each client or participant. Keep client type,
client label, exact model identifier, timestamp, source digests and raw answer
with the run. Never merge a human recording with an AI receipt. Human runs are
interactive and require an evaluator identifier; obtain informed agreement
before recording another person's answers, and keep identifying information out
of the transcript unless it is necessary and agreed. The published observations identify the client that produced each response. No human participant has supplied a response.

## Running trials

The browser offers the same questions and criterion weights. A respondent can select a role or request a random blind task. The reviewer can export a local JSON observation after marking. [Browser evaluation](https://chris-page-gov.github.io/okf-uk-national-curriculum/evaluation.html) · [Linked persona and question graph](../examples/personas.yamlld)

The harness uses only the Python standard library. The cited Markdown and
licence files are bundled under `evaluation/references/upstream/` for portable
verification; the curriculum Turtle files are under `source/upstream/`.

```bash
python3 evaluation/harness.py verify-source --source-root source/upstream
python3 evaluation/harness.py list
python3 evaluation/harness.py run --source-root source/upstream --client human --model evaluator-id --blind --shuffle
```

The evaluator reads the case ID mapping in the generated `evaluation/blind-key-*.json`;
keep that file private until grading is complete. Responses append to
`evaluation/runs.jsonl`. A local or otherwise confirmed free client can be run
once per client configuration; command text is split into arguments and invoked
without a shell, with the prompt on standard input:

```bash
python3 evaluation/harness.py run --source-root source/upstream --client command --command 'local-client --stdin' --label 'client-name/version' --model 'exact-model-id' --blind --shuffle
```

Only use a client whose access and cost are already confirmed as free or
included. The harness does not call paid APIs or discover client access. For an
existing Codex chat without a free command-line interface, use
`python3 evaluation/harness.py run --client codex-manual --label 'existing Codex chat' --model 'exact model and effort'`
and enter its answer for each displayed task. This is recorded distinctly from
human submissions and command-line clients. Do not present that procedure as
an independent model session.

For a locally installed CPU-only llama.cpp binary and a local GGUF file, the
included adapter accepts the paths through environment variables and removes
the CLI banner from the stored response:

```bash
CURRICULUM_LLAMA_CLI=/path/to/llama-cli \
CURRICULUM_GGUF_PATH=/path/to/model.gguf \
python3 evaluation/harness.py run --source-root source/upstream --client command \
  --command 'python3 evaluation/llama_cli_client.py' \
  --evidence-dir evaluation/trial-evidence --label 'local CPU client' \
  --model 'model name and SHA-256' --blind --shuffle --task-type discovery
```

## Grading and reporting

Two independent graders should score each criterion from 0 (absent or wrong), 1
(partial) or 2 (accurate and useful), and mark any observed failure checks.
Grading prompts the evaluator without hiding the response and appends
`evaluation/grades.jsonl`. The harness calculates an optional criterion-weighted
score. Always report raw criterion scores and failure flags alongside any
aggregate. A critical legal-status, fabricated-source or fabricated-content
failure should be reported separately and should not be cancelled by strengths
elsewhere. Resolve grader disagreement by recording a third adjudication, not by
silently overwriting either grade.

Report counts by client and case, completed versus missing tasks, independent
grader agreement, critical failure examples, source receipt validity and the
exact snapshot/model labels. Small owner-run trials are formative, not
representative of these personas, schools or model performance generally.
Report automated-client outputs as model-produced; human submissions as
participant-produced only when actually collected; and author-generated or
manual Codex answers as such. Do not claim observed persona coverage from the
case labels.

## Current trial status

Five local models answered the same 84 blind prompts. The walkthroughs show each answer, its marks, critical flags and a recommendation. Two AI reviewers independently marked the three new runs and Gemma 12B. A third settled disagreements. The historical Qwen trials retain their original grades. [Matched results and limitations](../evaluation/blind-model-comparison.md) · [Trial results](../evaluation/results-summary.md) · [Gemma 12B comparison](../evaluation/gemma-personas.md)

For the historical Qwen trials, a
second-model revision pass covered 22 cases with critical failures or recurring
evidence gaps. A separate open-book, source-linked route is reported apart from
generative scores. The evaluation replay validates the answer/evidence joins
and score records; it does not make the same-session marks independent.
[Coverage and marks](../validation/evaluation-trials.json) · [Application and correction trials](../evaluation/extension-summary.md) · [Case-by-case comparisons](../evaluation/case-comparisons.md)

The original runs and sampled grades are in `evaluation/runs.jsonl` and
`evaluation/grades.jsonl`. The 84 Qwen3 responses and criterion assessments are
in `evaluation/remediation-runs.jsonl` and
`evaluation/remediation-assessments.jsonl`. Follow-up responses and marks are
in `evaluation/follow-up-runs.jsonl` and
`evaluation/follow-up-assessments.jsonl`. Re-run the offline integrity and
join check with:

```bash
uv run --locked python scripts/check_evaluation.py
uv run --locked python scripts/check_gemma_personas.py
uv run --locked python scripts/check_blind_models.py
```
