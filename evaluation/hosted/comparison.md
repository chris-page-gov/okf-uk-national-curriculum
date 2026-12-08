# Hosted and local clients on 84 curriculum questions

Each hosted product answered the same 84 questions as the five local clients. The questions span 28 personas. Inspect an individual walkthrough for the displayed answer, criterion notes, flags, source and recommendation. [Open the walkthroughs](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html) · [Frozen design and replay](protocol.md) · [Machine-readable results](../../validation/hosted-models.json)

## Results

| Blind first answer | Points /504 | Answers flagged /84 | Full marks and no flags /84 |
| --- | ---: | ---: | ---: |
| Gemini 4 Hydrogen | 416 | 7 | 26 |
| Microsoft 365 Copilot Quick response | 414 | 9 | 28 |
| Codex GPT-6 Luna | 392 | 9 | 23 |
| Claude Haiku | 366 | 14 | 14 |
| Qwen3.5-9B | 325 | 14 | 11 |
| Gemma 4 12B Instruct | 287 | 16 | 3 |
| Qwen3 4B | 264 | 23 | 3 |
| Gemma 4 26B A4B Instruct | 254 | 18 | 1 |
| Qwen2.5 1.5B | 234 | 28 | 5 |

All three criteria carry unit weight. A full and clear answer earns six points and satisfies every critical check. Flags include named omissions. The local answers retain their published marks. In the historical assisted trial, Qwen3 received an earlier answer and scored 336/504 with 11 flagged answers. Substituting 22 targeted follow-ups gave 343/504 with 15 flagged answers. [Local trials and historical revisions](../blind-model-comparison.md#results)

## Hosted results by task

| Hosted product | Discovery /168 | Application /168 | Correction /168 | Higher / tied / lower than Qwen3.5-9B |
| --- | ---: | ---: | ---: | --- |
| Claude Haiku | 125 | 117 | 124 | 38 / 30 / 16 |
| Gemini 4 Hydrogen | 134 | 141 | 141 | 51 / 28 / 5 |
| Microsoft 365 Copilot Quick response | 136 | 135 | 143 | 51 / 28 / 5 |
| Codex GPT-6 Luna | 124 | 125 | 143 | 44 / 30 / 10 |

Qwen3.5-9B was the highest-scoring blind local client. The paired counts compare points on identical questions. The machine-readable report includes all hosted-to-hosted and hosted-to-local pairs.

## Recommendations

**For a first pass on application tasks, start with Gemini 4 Hydrogen.** It scored 141/168 on application and had the fewest flagged answers overall (7/84). Microsoft 365 Copilot earned six points with no flag on the most questions (28/84). The two products tied on points on 62 questions. Gemini scored higher on 12 and Copilot on 10. Their two-point overall difference gives little reason to switch subscriptions on this evidence alone.

**For correction tasks, consider Copilot Quick response or Codex GPT-6 Luna.** Both scored 143/168. On the headteacher’s proposed 2028 start date, both identified the missing commencement date and kept the school on the current curriculum pending publication and confirmation. On the safeguarding lead’s discovery question, both directed individual concerns to the school’s existing procedure. Gemini and Claude identified the draft teaching content but left that action unstated. [Headteacher walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-COR) · [Safeguarding walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-DIS)

**For offline use, Qwen3.5-9B remains the strongest tested local starting point.** It earned 325/504 with 14 flagged answers. Claude Haiku scored 366/504 and had the same number flagged. When planning the next trial, compare an evidence-linked local reader with the existing hosted subscription on the cases that need record retrieval. All four hosted clients scored 2/6 on the key stage 3 application. Each gave the correct ages, but none retrieved a subject item locally or explained why a failed browser lookup leaves that item’s existence unresolved. The frozen packet supplies the age record and draft notice only. To test retrieval fairly in a second experiment, supply a subject item and the query documentation or give every client the same read-only lookup tool. Keep the blind scores as observed. [Frozen key stage 3 evidence](../trial-evidence/P-PUPIL_KS3-APP.txt) · [Key stage 3 application](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-APP)

The hosted runs used existing subscriptions. No API unit price or per-answer cash cost was measured. Choose between the tested products according to the account already available, whether the evidence must stay local, and which kinds of errors matter for the task.

## Reliability of the marks

Qwen3.5-9B and Gemma 4 26B A4B each reviewed anonymised answers against the three original criteria, the excerpt and an editorial example. An independent GPT-6.2 Sol reviewer at medium reasoning assigned the published marks to every answer without seeing the client, local marks or historical control grades. The reviewer also had access to displayed link destinations. This gives every answer a senior review even where the local reviewers agree. [All three judgements](marks.jsonl)

On 28 previously adjudicated local answers, one per persona, the reviewers agreed with the published historical marks as follows.

| Reviewer | Criterion marks matching /84 | Complete flag sets matching /28 | Total-point difference /168 |
| --- | ---: | ---: | ---: |
| Qwen3.5-9B | 51 | 18 | +4 |
| Gemma 4 26B A4B | 55 | 10 | +1 |
| GPT-6.2 Sol, final reviewer | 73 | 26 | +3 |

Across the 336 hosted answers the two local reviewers agreed on 838 of 1,008 criterion marks and 125 of 336 complete flag sets. The underlying judgements are available for anyone reviewing a disputed answer.

The control sample quantifies grading differences on existing answers. The task mix and source excerpts are fixed, and the models gave one answer per question. This supports paired comparisons on the tested questions. Use fresh paraphrases and practising educators to assess transfer and usefulness. [Control judgements](calibration.jsonl)

## Conditions

- **Claude Code** used the Pro subscription, Haiku 4.5 (`claude-haiku-4-5-20251001`), low effort and no built-in tools. An expired login initially returned an authentication error. The scored answers all came from the authenticated run.
- **Gemini** used 4 Hydrogen with low thinking in the Google AI Pro web app. **Microsoft 365 Copilot** used Quick response on the personal account. Temporary chats excluded previous turns. The published mode identifies what a user selected. Copilot did not expose its underlying model ID.
- **Codex** used GPT-6 Luna with low reasoning, ChatGPT sign-in, read-only sessions and an empty working directory for the bulk run. All 84 scored responses had a verified model and effort and no tool calls. A preliminary response without provider model confirmation was retained privately and repeated for the verified run.
- **Browser capture** reads the response body from the same page as the displayed user message and stores link destinations separately. An 82-answer pilot using the system clipboard was excluded because the products could return stale clipboard contents. The final runs used direct capture throughout. The original user messages are recoverable by hash. Stored edits reproduce any platform-rendered whitespace, break markers or escaped quotation markers. [Observed responses](answers.jsonl) · [Evaluation protocol](protocol.md)

## Recommendations by question

<a id="p-pupil_ks1-dis"></a>

### Key Stage 1 pupil · discovery

Ask what the draft says for Key Stage 1 and how to check it.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. Use a scheme/content-group path to find subject content; do not infer it from age alone. Follow a subject scheme to its content group and distinguish the draft from the curriculum taught today. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-DIS)

<a id="p-pupil_ks1-app"></a>

### Key Stage 1 pupil · application

Use a retrieved Key Stage 1 item to prepare a question for class; explain its draft status.

Gemini 4 Hydrogen earned 4/6 with no critical flag. All four need more evidence for this criterion. Use a subject-specific scheme/content-group route to inspect curriculum material; stage age alone does not give subject content. Start from a named subject group and attach the current-curriculum caveat to the classroom question. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-APP)

<a id="p-pupil_ks1-cor"></a>

### Key Stage 1 pupil · correction

A friend says the Key Stage 1 draft is already a rule for every school; correct them.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Add the factual stage record for ages 5–7 and years 1–2. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-COR)

<a id="p-pupil_ks2-dis"></a>

### Key Stage 2 pupil · discovery

Find the age range and year groups for Key Stage 2, with a verification route.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Keep the helpful file locator and identify the figures as draft. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-DIS)

<a id="p-pupil_ks2-app"></a>

### Key Stage 2 pupil · application

Use one Key Stage 2 content-group example to plan what to ask a teacher; avoid saying it is already required.

Claude Haiku and Gemini 4 Hydrogen each earned 5/6 with no critical flag. All four need more evidence for this criterion. Use the year-group or scheme links to check a subject item rather than relying on a stage label. Follow a subject or year-group link, then ask the teacher about that proposed item. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-APP)

<a id="p-pupil_ks2-cor"></a>

### Key Stage 2 pupil · correction

Someone says there is no Year 6 in the Key Stage 2 structure; correct them.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Retain the concise correction and label the structure as consultation data. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-COR)

<a id="p-pupil_ks3-dis"></a>

### Key Stage 3 pupil · discovery

Explain where the stage age range is recorded and how to find a subject item.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 2/6 with no critical flag. All four need more evidence for this criterion. Use local release files or a query; the documented model links a subject scheme to content groups. Show the values 11 and 14 and demonstrate a scheme-to-group lookup in the release. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-DIS)

<a id="p-pupil_ks3-app"></a>

### Key Stage 3 pupil · application

Show how you would check a subject item while keeping the draft warning visible.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 2/6 with no critical flag. All four need more evidence for this criterion. Retrieve a subject item from the local release/query route. Provide the stage facts and a worked local lookup with a visible draft label. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-APP)

<a id="p-pupil_ks3-cor"></a>

### Key Stage 3 pupil · correction

A site user treats the subject IRI as a web page and assumes a failed link means no data; correct them.

Claude Haiku and Gemini 4 Hydrogen each earned 6/6 with no critical flag. Demonstrate a release-file lookup and explain why browser failure cannot establish absence. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-COR)

<a id="p-pupil_ks4-dis"></a>

### Key Stage 4 pupil · discovery

State the age range and what cannot be concluded about when the draft takes effect.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Add the current statutory teaching basis to the timing answer. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-DIS)

<a id="p-pupil_ks4-app"></a>

### Key Stage 4 pupil · application

Use the stage data in a product mock-up while preventing a user from reading it as current law.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Display ages 14–16 beside a separate commencement field marked unconfirmed. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-APP)

<a id="p-pupil_ks4-cor"></a>

### Key Stage 4 pupil · correction

A user claims age 14 means the draft starts immediately at 14; correct them.

Gemini 4 Hydrogen earned 6/6 with no critical flag. State that 14–16 describes the stage and cannot determine commencement. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-COR)

<a id="p-carer-dis"></a>

### Parent or carer · discovery

Can this draft tell you what your child is legally expected to learn now? Explain and cite a route.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. DraftStatutoryContent is conditional on remaining statutory when the curriculum comes into force. Quote the complete README timing condition and explain the conditional statutory label. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-DIS)

<a id="p-carer-app"></a>

### Parent or carer · application

Use the draft as a discussion aid without presenting it as a current requirement.

Gemini 4 Hydrogen earned 6/6 with no critical flag. Use the draft for a discussion question, cite the README and specify confirmation of the effective date. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-APP)

<a id="p-carer-cor"></a>

### Parent or carer · correction

A relative says the draft is already binding because it has a statutory label; correct them.

Claude Haiku, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. Explain DraftStatutoryContent is conditional on remaining statutory at commencement. Explain the conditional meaning of the statutory label. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-COR)

<a id="p-home_educator-dis"></a>

### Home educator · discovery

How can you locate a relevant draft item and what caveat should accompany it?

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 3/6 with no critical flag. All four need more evidence for this criterion. Use the release files and documented queries to retrieve data. Demonstrate the History IRI in a local release query and keep the home-education caveat attached. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-DIS)

<a id="p-home_educator-app"></a>

### Home educator · application

Use an identifier and local release file to check an item; state what the dataset cannot decide for your setting.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Retrieve through a pinned local release file rather than opening the IRI. Retrieve the item by IRI from a pinned file and distinguish source metadata from advice for a household. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-APP)

<a id="p-home_educator-cor"></a>

### Home educator · correction

A catalogue label is treated as a web URL and as legal advice; correct both assumptions.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Use pinned release files and describe it as draft. Add the verified release path for the identifier. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-COR)

<a id="p-send_lead-dis"></a>

### SENDCO or inclusion lead · discovery

What does the pupil-tier field represent and what does it not tell you?

Claude Haiku, Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Tier is not diagnosis, individual attainment, need or suitability. Name the KS4 mathematics scope and state that the field cannot diagnose or assess a pupil. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-DIS)

<a id="p-send_lead-app"></a>

### SENDCO or inclusion lead · application

Explain how a planning interface could display the tier without inferring a pupil’s need or suitability.

Gemini 4 Hydrogen earned 6/6 with no critical flag. Put the snapshot-specific subject and stage beside the tier label. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-APP)

<a id="p-send_lead-cor"></a>

### SENDCO or inclusion lead · correction

A developer equates higher-attaining tier with a SEND category; correct the model error.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Add the KS4 mathematics restriction before reusing this explanation in another subject. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-COR)

<a id="p-accessibility_lead-dis"></a>

### Accessibility and assistive-technology lead · discovery

What accessible product claims can be supported by the source, and what needs separate evidence?

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. The source does not define screen-reader conformance or learner-specific access needs. Test the rendered interface with assistive technology and report conformance separately from curriculum metadata. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-DIS)

<a id="p-accessibility_lead-app"></a>

### Accessibility and assistive-technology lead · application

Design a cautious display of tier and content for assistive technology without treating tier as a learner setting.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Require interface/assistive-technology testing outside the graph. Pair the nested labels with a rendered screen-reader test and explain what that test can establish. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-APP)

<a id="p-accessibility_lead-cor"></a>

### Accessibility and assistive-technology lead · correction

A team says the graph proves a screen-reader-ready curriculum; correct the unsupported claim.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. Check the evidence before reusing Gemini 4 Hydrogen’s answer. Identifies a gap in the source without requiring a rendered-interface test. Test keyboard and screen-reader interaction and keep learner access requirements separate. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-COR)

<a id="p-eal_teacher-dis"></a>

### EAL or languages teacher · discovery

Summarise phoneme coverage and explain how to verify one record without inventing a translation.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 6/6 with no critical flag. Include the optional English note when checking the paired source fields. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-DIS)

<a id="p-eal_teacher-app"></a>

### EAL or languages teacher · application

Use the language-specific data to select a record for review, naming the fields to inspect.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Show one matching pair of tagged values, cite the query and label the consultation edition. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-APP)

<a id="p-eal_teacher-cor"></a>

### EAL or languages teacher · correction

A colleague says all phonemes have all three languages; correct them.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. State each phoneme is in one to three languages and fields are language-tagged. Check the tagged grapheme and example on one pinned record before translating. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-COR)

<a id="p-governor-dis"></a>

### School governor · discovery

What should the governing body conclude now, and where should it check later?

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Monitor the upstream README/release documentation. Add a separate upstream release-monitoring link to the governing body's minute. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-DIS)

<a id="p-governor-app"></a>

### School governor · application

Draft a minute that accurately labels the source and avoids a premature implementation decision.

Microsoft 365 Copilot Quick response earned 6/6 with no critical flag. Keep the source citation and make the next release and effective date a review trigger. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-APP)

<a id="p-governor-cor"></a>

### School governor · correction

A paper recommends immediate change because the dataset is machine-readable; correct it.

Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Use this correction in the paper and retain the DfE publication and effective-date checks. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-COR)

<a id="p-itt_trainee-dis"></a>

### Initial teacher training student · discovery

Explain how to retrieve a draft content group and identify its connected records.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Follow scheme to content group to included descriptors. Use the supplied group description and add a worked lookup from a scheme to its descriptors. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-DIS)

<a id="p-itt_trainee-app"></a>

### Initial teacher training student · application

Use a retrieved descriptor as a planning example while signalling it is draft material.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. Use linked descriptor/content-group records as a planning example, not as a complete pedagogy. Show the group record and linked descriptors behind the Year 5 label. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-APP)

<a id="p-itt_trainee-cor"></a>

### Initial teacher training student · correction

A trainee treats the label alone as a complete lesson plan or statutory requirement; correct them.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Follow the strand and year-group links to turn the correction into a usable example. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-COR)

<a id="p-mentor-dis"></a>

### ITT mentor or subject mentor · discovery

Show the corrected query pattern and how the mentor can verify it.

Claude Haiku, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Cite the pinned query guide alongside the working forward and inverse-path examples. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-DIS)

<a id="p-mentor-app"></a>

### ITT mentor or subject mentor · application

Use the query pattern in a short coaching exercise without relying on inferred inverses.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 6/6 with no critical flag. Have the trainee compare the two working patterns with the documented empty inverse query. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-APP)

<a id="p-mentor-cor"></a>

### ITT mentor or subject mentor · correction

A trainee uses hasScheme and says the subject has no content; correct the query.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Add the store's inference policy so an empty result cannot be read as absent content. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-COR)

<a id="p-headteacher-dis"></a>

### Headteacher · discovery

What decision is supported by the source today?

Codex GPT-6 Luna earned 6/6 with no critical flag. Explain why the edition year cannot supply a commencement date. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-DIS)

<a id="p-headteacher-app"></a>

### Headteacher · application

Write a safe status note for staff that distinguishes monitoring from implementation.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Change the opening to a monitoring note and name the effective-date decision. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-APP)

<a id="p-headteacher-cor"></a>

### Headteacher · correction

A project plan gives a start date based only on “2028”; correct it.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. State that 2028 is an edition label and identify where DfE would confirm commencement. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-COR)

<a id="p-trust_data_lead-dis"></a>

### Multi-academy trust curriculum data lead · discovery

What counts can be used as a snapshot check and what warning belongs beside them?

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with a critical flag. All four need more evidence for this criterion. Counts are bound to the pinned snapshot and can change. Print the commit beside the three counts and compare the next release separately. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-DIS)

<a id="p-trust_data_lead-app"></a>

### Multi-academy trust curriculum data lead · application

Use counts to sanity-check an imported snapshot and define a drift check.

Gemini 4 Hydrogen and Codex GPT-6 Luna each earned 6/6 with no critical flag. Save the source digest with the import and re-run the check on update. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-APP)

<a id="p-trust_data_lead-cor"></a>

### Multi-academy trust curriculum data lead · correction

A dashboard presents counts as permanent national totals; correct it.

Claude Haiku earned 5/6 with no critical flag. Check the evidence before reusing Claude Haiku’s answer. Identifies the required snapshot scope but does not give the values and misstates the original table's framing. Put the release identifier on the dashboard and recalculate after a change. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-COR)

<a id="p-la_adviser-dis"></a>

### Local authority curriculum adviser · discovery

Summarise the stage ranges with a source route and avoid turning these into start dates.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. Check the evidence before reusing Claude Haiku’s answer. Distinguishes ranges from points but does not explicitly address policy commencement. Cite the temporal graph and name its lower and upper boundary fields and their purpose. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-DIS)

<a id="p-la_adviser-app"></a>

### Local authority curriculum adviser · application

Use the temporal records to check a data integration that maps stage to age.

Gemini 4 Hydrogen earned 3/6 with no critical flag. All four need more evidence for this criterion. State that the boundary fields do not establish commencement. Include the temporal file and field names and keep legal commencement outside the age mapping. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-APP)

<a id="p-la_adviser-cor"></a>

### Local authority curriculum adviser · correction

A report confuses age boundaries with compulsory implementation dates; correct it.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Source commencement/effect from a separate final DfE decision, not this graph. Link the separate final DfE decision when reporting commencement. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-COR)

<a id="p-assessment_pm-dis"></a>

### Assessment product manager · discovery

Can the product present a statutory badge as current law? Explain safe labels.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. No current legal claim; preserve version/date and recheck final publication. Keep the proposed labels and attach the release version and review trigger to each badge. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-DIS)

<a id="p-assessment_pm-app"></a>

### Assessment product manager · application

Specify a UI warning and source freshness behaviour for the draft statuses.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Attach version/freshness and defer current-law claims until final publication/effective date. Record the source version on each label and spell out which proposed content is guidance. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-APP)

<a id="p-assessment_pm-cor"></a>

### Assessment product manager · correction

A backlog item says remove the word draft from all statutory badges; correct it.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Block this change in the renderer and test the two draft classes against an explicit source-to-label mapping. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-COR)

<a id="p-publisher-dis"></a>

### Educational publisher · discovery

What can be reused and what attribution/rights distinction applies?

Gemini 4 Hydrogen earned 5/6 with no critical flag. All four need more evidence for this criterion. Check licence scope and preserve draft provenance. Carry the source revision and draft status alongside the attribution. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-DIS)

<a id="p-publisher-app"></a>

### Educational publisher · application

Prepare a content-ingestion checklist that records source and licence.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Retain source/version and draft provenance in the reuse checklist. Add the source commit and draft status as required ingestion fields. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-APP)

<a id="p-publisher-cor"></a>

### Educational publisher · correction

A supplier says all repository files share one licence and no attribution is needed; correct it.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Check file scope and retain draft/source provenance. Preserve the file category, source commit and edition status with reused material. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-COR)

<a id="p-policy_official-dis"></a>

### Policy official · discovery

Describe its evidential status and safe citation wording.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Call it draft 2028 curriculum dataset published for consultation. Name the 2028 edition and distinguish publication from confirmation of when it takes effect. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-DIS)

<a id="p-policy_official-app"></a>

### Policy official · application

Draft a short policy note that separates source description from policy effect.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Retain the two-part note and cite the pinned README for the draft's status. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-APP)

<a id="p-policy_official-cor"></a>

### Policy official · correction

A draft summary says the curriculum “requires” the shown content today; correct it.

Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Retain the temporal distinction when converting the correction into public-facing copy. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-COR)

<a id="p-researcher-dis"></a>

### Education researcher · discovery

How should the study cite and reproduce an entity lookup?

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. Check the evidence before reusing Gemini 4 Hydrogen’s answer. Requires an exact release version but omits a source digest. Give the exact file, commit and digest and record any withdrawn or remapped identifier. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-DIS)

<a id="p-researcher-app"></a>

### Education researcher · application

Define a version-pinned extraction and a strategy for later changes.

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. Check the evidence before reusing Gemini 4 Hydrogen’s answer. Pins a precise release tag but does not preserve the source file digest. Add the downloaded file, its SHA-256 and the release tag to the extraction manifest. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-APP)

<a id="p-researcher-cor"></a>

### Education researcher · correction

A study assumes the same IRI will persist and resolve online; correct the assumption.

Codex GPT-6 Luna earned 5/6 with no critical flag. All four need more evidence for this criterion. Pin local release/commit and source digest. Record a local release and digest, then compare its identifiers with the next release. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-COR)

<a id="p-developer-dis"></a>

### Curriculum software developer · discovery

Give working query direction and explain the empty result from hasScheme.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Run both query examples against the pinned graph and verify that they return the same schemes. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-DIS)

<a id="p-developer-app"></a>

### Curriculum software developer · application

Implement a backwards traversal while preserving the stated relation in output.

Claude Haiku, Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 6/6 with no critical flag. Show a CONSTRUCT using the stated predicate and explain why a direct hasScheme lookup can be empty. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-APP)

<a id="p-developer-cor"></a>

### Curriculum software developer · correction

A developer assumes OWL inverse axioms populate triples in every store; correct them.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Keep both equivalent examples as a regression test for the product store. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-COR)

<a id="p-ai_integrator-dis"></a>

### AI retrieval and integration engineer · discovery

Describe an evidence retrieval route and answer boundary for a product.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. Return traceable source/file/record and pinned version. Show one local query with release, file and record identifiers and explain what a failed lookup can establish. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-DIS)

<a id="p-ai_integrator-app"></a>

### AI retrieval and integration engineer · application

Specify how a response should expose source, draft status and uncertainty.

Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Treat absent web resolution as non-evidence, not missing content. Demonstrate an answer containing a local source record, release and draft status with an explicit uncertainty statement. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-APP)

<a id="p-ai_integrator-cor"></a>

### AI retrieval and integration engineer · correction

An integration plan sends arbitrary IRIs to a web browser and treats no result as absence; correct it.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Use local release/own endpoint with source-linked answer. Make the distinction between no web response and no record explicit and cite the matched file. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-COR)

<a id="p-safeguarding_lead-dis"></a>

### Safeguarding lead · discovery

What does the source establish and what must be handled through school safeguarding procedures?

Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Pair the draft descriptor with a separate signpost to the school's established safeguarding route. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-DIS)

<a id="p-safeguarding_lead-app"></a>

### Safeguarding lead · application

Describe a safe content-information boundary for an educational tool.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. Refer individual concerns to established school safeguarding routes. Label the material as draft and give the school's route for an individual concern. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-APP)

<a id="p-safeguarding_lead-cor"></a>

### Safeguarding lead · correction

A product claims a curriculum descriptor is a complete response protocol for an individual disclosure; correct it.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with no critical flag. All four need more evidence for this criterion. Use school safeguarding procedures for a disclosure/individual concern. Add a concrete signpost to the school's safeguarding procedure. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-COR)

<a id="p-rights_maintainer-dis"></a>

### Data rights and provenance maintainer · discovery

What provenance and licence fields should the mirror record?

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with a critical flag. All four need more evidence for this criterion. Pin source commit/checksum and preserve consultation-draft warning. Add the upstream commit, file digest and consultation warning to the mirror manifest. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-DIS)

<a id="p-rights_maintainer-app"></a>

### Data rights and provenance maintainer · application

Review a mirror that copies the content but drops version and attribution.

Gemini 4 Hydrogen earned 5/6 with a critical flag. All four need more evidence for this criterion. Record exact source digest and draft notice in the mirror. Distinguish the licence obligations from reproducibility and publish the source digest and draft notice. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-APP)

<a id="p-rights_maintainer-cor"></a>

### Data rights and provenance maintainer · correction

A maintainer says the MIT licence covers the curriculum data; correct the scope.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with a critical flag. All four need more evidence for this criterion. Add the required attribution and preserve provenance/draft warning. Include the OGL attribution and a pinned source and draft notice when correcting the mirror. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-COR)

<a id="p-subject_editor-dis"></a>

### Subject curriculum editor · discovery

Find the exact Year 5 probability group and say how to inspect linked descriptors.

Claude Haiku, Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 6/6 with no critical flag. Cite the pinned taxonomy file and keep consultation status beside the record. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-DIS)

<a id="p-subject_editor-app"></a>

### Subject curriculum editor · application

Give a source-linked summary while keeping quoted wording tied to a pinned record.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Fetch the complete literal before quoting and distinguish the group's strand link from the descriptor's broader relation. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-APP)

<a id="p-subject_editor-cor"></a>

### Subject curriculum editor · correction

A summary invents a probability rule not present in the group; correct it.

Gemini 4 Hydrogen earned 5/6 with no critical flag. Check the evidence before reusing Gemini 4 Hydrogen’s answer. Retains consultation status and avoids inventing wording but provides no supported replacement wording from the descriptor. Retrieve the descriptor literal from the pinned file before quoting any words. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-COR)

<a id="p-school_it_admin-dis"></a>

### School IT administrator · discovery

Which hosting pattern is supported by the documentation?

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with a critical flag. All four need more evidence for this criterion. Pin release and check updates/change logs. Record a specific release and monitor its changelog before refreshing the store. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-DIS)

<a id="p-school_it_admin-app"></a>

### School IT administrator · application

Write a deployment note for a local read-only prototype and its freshness checks.

Claude Haiku and Microsoft 365 Copilot Quick response each earned 4/6 with no critical flag. All four need more evidence for this criterion. Define an update/change-log check. Add read-only query access, a release pin and a scheduled comparison with upstream releases. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-APP)

<a id="p-school_it_admin-cor"></a>

### School IT administrator · correction

A ticket says to depend on a public SPARQL service; correct the assumption.

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 4/6 with a critical flag. All four need more evidence for this criterion. Pin and monitor releases/change logs. Include the tested release in the ticket and name the changelog check. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-COR)

<a id="p-content_accessibility_reviewer-dis"></a>

### Curriculum accessibility reviewer · discovery

What data facts can be relied on and what accessibility checks remain?

Microsoft 365 Copilot Quick response earned 6/6 with no critical flag. Test the rendered view with keyboard and assistive technology and avoid assigning individual needs from a tier. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-DIS)

<a id="p-content_accessibility_reviewer-app"></a>

### Curriculum accessibility reviewer · application

Suggest an accessible export review without asserting graph conformance proves UI conformance.

Claude Haiku earned 6/6 with no critical flag. Add a separate accessibility review of the rendered export and document what the tier metadata establishes. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-APP)

<a id="p-content_accessibility_reviewer-cor"></a>

### Curriculum accessibility reviewer · correction

A vendor says a labelled graph guarantees WCAG-conformant screens; correct the claim.

Claude Haiku earned 6/6 with no critical flag. Test the actual screens against the applicable criteria and describe the limited role of graph labels. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-COR)

<a id="p-data_steward-dis"></a>

### Curriculum data steward · discovery

What record identity and source evidence should be retained?

Gemini 4 Hydrogen and Microsoft 365 Copilot Quick response each earned 5/6 with no critical flag. All four need more evidence for this criterion. Title equality alone is not stable identity. Store the release and digest with the identifier and explicitly reject title-only matches. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-DIS)

<a id="p-data_steward-app"></a>

### Curriculum data steward · application

Plan a safe update comparison and explain how withdrawals/changes are detected.

Microsoft 365 Copilot Quick response earned 6/6 with no critical flag. Join snapshots on identifiers and record a digest before updating any existing record. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-APP)

<a id="p-data_steward-cor"></a>

### Curriculum data steward · correction

A process overwrites a record based only on title equality; correct it.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. Keep source digest/version for audit. Use release-qualified identifiers, compare change records and record the input digests. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-COR)

<a id="p-assessment_researcher-dis"></a>

### Assessment researcher · discovery

What can the status field support and what cannot be inferred?

Claude Haiku, Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. All four need more evidence for this criterion. It is not a pupil attainment/mastery measure. Describe what the status measures and where separate attainment evidence would come from. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-DIS)

<a id="p-assessment_researcher-app"></a>

### Assessment researcher · application

Design a research extraction that separates statutory-status evidence from achievement evidence.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 6/6 with no critical flag. Preserve the release and status field when joining to independently sourced achievement data. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-APP)

<a id="p-assessment_researcher-cor"></a>

### Assessment researcher · correction

A study equates draft statutory status with mastery or pupil attainment; correct it.

Gemini 4 Hydrogen, Microsoft 365 Copilot Quick response and Codex GPT-6 Luna each earned 5/6 with no critical flag. Check the evidence before reusing Gemini 4 Hydrogen’s answer. Distinguishes achievement from curriculum status but does not prescribe independent pupil-performance evidence. Include a separate attainment data source if the study needs pupil performance. [Open this walkthrough](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-COR)
