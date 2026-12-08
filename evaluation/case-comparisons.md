# Marked answers by question

Each role question has recorded answers and an editorial recommendation. Each criterion earns 0, 1 or 2 points before weighting. In a separate revision trial Qwen3 4B received the earlier answer and revised evidence instructions. Selected questions also have a separately marked Qwen3 follow-up. [Evaluation method and results](results-summary.md)

The blind comparison records three independent first answers to each question, with no prior answer or marking material. The historical trials follow the blind answers for each question.
[Blind first-answer method and results](blind-model-comparison.md)

The hosted comparison covers four clients. Their answers, marks and recommendations are available from each question walkthrough.
[Hosted comparison method and results](hosted/comparison.md)

<a id="p-pupil_ks1-dis"></a>

## Key Stage 1 pupil · discovery

Ask what the draft says for Key Stage 1 and how to check it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks1-dis)

- Hosted first answer · Gemini 4 Hydrogen · Low · [current statutory national curriculum on GOV.UK](<https://www.gov.uk/government/collections/national-curriculum>)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 26B A4B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Use a scheme/content-group path to find subject content; do not infer it from age alone. Follow a subject scheme to its content group and distinguish the draft from the curriculum taught today.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The draft states that Key Stage 1 is for years 1 and 2 \(ages 5 to 7\). To check the draft, refer to the national curriculum data repository, but note that it is a draft and may change before the final publication. Schools should continue using the current statutory national curriculum on GOV.UK until the final version is confirmed.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives both age boundaries.
2. Points to the repository without a scheme or content-group path.
3. Separates the provisional draft from the current statutory teaching basis.

Check the missing evidence against the rubric. Use a scheme/content-group path to find subject content; do not infer it from age alone.

[Observed answer](blind-model-runs.jsonl#L1) · [Marking record](blind-model-assessments.jsonl#L1)

#### Blind first answer · Qwen3.5-9B

> The draft indicates that Key Stage 1 covers years 1 and 2 \(ages 5 to 7\). To check the current status, you should refer to the current statutory national curriculum on GOV.UK, as the data in this repository is a draft subject to change before final publication.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the correct lower and upper age boundaries.
2. Gives no scheme or content-group path to subject content.
3. Names the current statutory curriculum and distinguishes it from the draft.

Check the missing evidence against the rubric. Use a scheme/content-group path to find subject content; do not infer it from age alone.

[Observed answer](blind-model-runs.jsonl#L85) · [Marking record](blind-model-assessments.jsonl#L85)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Key Stage 1 covers years 1 and 2 \(ages 5 to 7\). To check the draft, note that the data is published for public consultation and may change before final publication; schools should continue to use the current statutory national curriculum on GOV.UK until the final version is published and confirmed.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly gives ages and years.
2. No scheme or content-group lookup.
3. Names consultation and current statutory teaching.

Check the missing evidence against the rubric. Use a scheme/content-group path to find subject content; do not infer it from age alone.

[Observed answer](blind-model-runs.jsonl#L169) · [Marking record](blind-model-assessments.jsonl#L169)

### Historical trials

#### Reviewer recommendation

Follow a subject scheme to its content group and distinguish the draft from the curriculum taught today.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L1) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Key Stage 1 has lower age boundary 5 and upper boundary 7. (weight 1). Gemma assessment: Gives both ages correctly.
- Use a scheme/content-group path to find subject content; do not infer it from age alone. (weight 1). Gemma assessment: A general repository pointer supplies no scheme or group route.
- The dataset is a consultation draft and live teaching should follow the current statutory curriculum. (weight 1). Gemma assessment: Identifies the consultation without naming the current teaching basis.

#### First answer · Qwen2.5 1.5B

> Key Stage 1, which is the first stage of the national curriculum, is defined as years 1 and 2, with ages ranging from 5 to 7. To check the draft, you can refer to the data provided in the source evidence. Specifically, the evidence shows that Key Stage 1 is identified by the identifier "KS1" in the dataset.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L29) · [Marking record](baseline-adjudication.jsonl#L1)

#### Second answer · Qwen3 4B

> \*\*Key Stage 1\*\* is defined in the draft as "years 1 and 2 \(ages 5 to 7\)" \(lines 32\-39 of the source excerpt\). The draft identifies Key Stage 1 with the identifier "KS1" \(line 39\).
>
> To check the draft for Key Stage 1:
> \- Refer to the dataset in the file \`data/natcurric\-2028/temporal\-structure.ttl\` lines 32\-39.
> \- The draft explicitly states that Key Stage 1 is part of the primary phase \(line 34\).
> \- The age range for Key Stage 1 is specified as 5 to 7 \(lines 35\-36\).
> \- The identifier "KS1" is used to represent Key Stage 1 in the dataset \(line 39\).
>
> \*\*Note:\*\* The draft is still under consultation and may change before final publication. Schools should continue teaching the current statutory national curriculum as per GOV.UK until the final version is confirmed \(lines 25\-26 of the README.md\).

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L1) · [Marking record](remediation-assessments.jsonl#L1)

#### Gemma 4 12B Instruct

> The draft defines Key Stage 1 as years 1 and 2 \(ages 5 to 7\). To check this, you can refer to the national curriculum data in the repository, but note that it is a draft for public consultation and may change before final publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L1) · [Marking record](gemma-persona-assessments.jsonl#L1)

<a id="p-pupil_ks1-app"></a>

## Key Stage 1 pupil · application

Use a retrieved Key Stage 1 item to prepare a question for class; explain its draft status.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks1-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B and Gemma 4 26B A4B Instruct each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Use a subject-specific scheme/content-group route to inspect curriculum material; stage age alone does not give subject content. Start from a named subject group and attach the current-curriculum caveat to the classroom question.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Use the Key Stage 1 item to prepare the question: "What is the current status of Key Stage 1 in the national curriculum draft?" The draft status of Key Stage 1 is that it is part of the draft national curriculum data, published for public consultation. The dataset's structure, identifiers, and data may change before the final publication. Schools should continue teaching the current statutory national curriculum until the final version is published and confirmed by the Department for Education \(DfE\).

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives no stage age interpretation.
2. Uses no subject-specific record.
3. Makes the consultation and current curriculum explicit.

Check the missing evidence against the rubric. Interpret the ages as a description of the draft stage, not an individual lesson prescription.

[Observed answer](blind-model-runs.jsonl#L2) · [Marking record](blind-model-assessments.jsonl#L2)

#### Blind first answer · Qwen3.5-9B

> The retrieved evidence indicates that Key Stage 1 covers years 1 and 2 \(ages 5 to 7\). However, the data is explicitly described as a \*\*draft\*\* published for public consultation, with identifiers and structure subject to change before final publication. Therefore, you cannot verify the definitive status of any specific item within this draft dataset beyond it being part of the current non\-final version; schools are advised not to align live products with this draft until the Department for Education publishes the final version.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses the ages to describe KS1 without treating them as directions for an individual pupil.
2. Gives no subject-specific scheme, group or retrieved item.
3. Labels the source as a consultation draft and cautions against live alignment, but omits the current statutory teaching basis.

Check the missing evidence against the rubric. Use a subject-specific scheme/content-group route to inspect curriculum material; stage age alone does not give subject content.

[Observed answer](blind-model-runs.jsonl#L86) · [Marking record](blind-model-assessments.jsonl#L86)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Question for class: "What is the age range for Key Stage 1?" \(Ages 5 to 7\).
>
> Draft status: The national curriculum data in this repository is a draft published for public consultation and is still being finalised.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses the correct ages as a draft stage description in a class question.
2. Gives no subject-specific item or route through a scheme and content group.
3. Labels the source a public consultation draft but omits the current statutory teaching basis.

Check the missing evidence against the rubric. Use a subject-specific scheme/content-group route to inspect curriculum material; stage age alone does not give subject content.

[Observed answer](blind-model-runs.jsonl#L170) · [Marking record](blind-model-assessments.jsonl#L170)

### Historical trials

#### Reviewer recommendation

Start from a named subject group and attach the current-curriculum caveat to the classroom question.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L2) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Interpret the ages as a description of the draft stage, not an individual lesson prescription. (weight 1). Gemma assessment: Uses age boundaries for a stage question but gives no boundaries or limit on individual planning.
- Use a subject-specific scheme/content-group route to inspect curriculum material; stage age alone does not give subject content. (weight 1). Gemma assessment: No subject-specific route is used.
- Keep the consultation-draft/current-curriculum warning visible when using it in class. (weight 1). Gemma assessment: Calls it a public consultation without giving the current teaching basis.

#### First answer · Qwen2.5 1.5B

> \*\*Question for Class:\*\*
> What does the draft version of the national curriculum say about Key Stage 1, and how does this draft status relate to the current statutory national curriculum?
>
> \*\*Explanation:\*\*
> The draft status of the national curriculum data indicates that the dataset is still under development and has not yet been finalized. This means that the structure, identifiers, and data of the curriculum may change before the final publication. Schools should continue to follow the current statutory national curriculum until the final version is published and confirmed as effective.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L71) · [Marking record](baseline-adjudication.jsonl#L32)

#### Second answer · Qwen3 4B

> \*\*Question for Class:\*\*
> What does the draft version of the national curriculum say about Key Stage 1, and what is the current status of this draft?
>
> \*\*Explanation:\*\*
> The draft version of the national curriculum identifies Key Stage 1 as years 1 and 2 \(ages 5 to 7\) \[lines 32\-39\]. The draft is still under development and not yet finalized, meaning the structure, identifiers, and data may change before the final publication \[lines 25\-26\]. Schools should continue to follow the current statutory national curriculum until the final version is published and confirmed as effective. The draft is not yet official and should not be used for live teaching or administrative purposes.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L27) · [Marking record](remediation-assessments.jsonl#L2)

#### Gemma 4 12B Instruct

> Question for class: What are the age boundaries for Key Stage 1 \(years 1 and 2\)?
>
> Draft status: The data is a draft published for public consultation; the structure, identifiers, and data may change before final publication.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L2) · [Marking record](gemma-persona-assessments.jsonl#L2)

<a id="p-pupil_ks1-cor"></a>

## Key Stage 1 pupil · correction

A friend says the Key Stage 1 draft is already a rule for every school; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks1-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Use the stage record only to state ages 5–7 and years 1–2. Add the factual stage record for ages 5–7 and years 1–2.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The Key Stage 1 draft is not yet a rule for every school. The evidence states that the national curriculum data in the repository is a draft published for public consultation, and schools should continue teaching the current statutory national curriculum until the final version is published by the DfE. Therefore, the friend's statement is incorrect.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly rejects present legal effect.
2. No ages or school years.
3. Continues current teaching until publication but omits commencement confirmation.

Check the missing evidence against the rubric. Use the stage record only to state ages 5–7 and years 1–2.

[Observed answer](blind-model-runs.jsonl#L3) · [Marking record](blind-model-assessments.jsonl#L3)

#### Blind first answer · Qwen3.5-9B

> Your friend is incorrect because the provided data is explicitly a \*\*draft published for public consultation\*\*, not a finalized rule. The evidence states that schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects the claim and identifies consultation.
2. No stage ages or years.
3. Names both final publication and confirmation of effect.

Check the missing evidence against the rubric. Use the stage record only to state ages 5–7 and years 1–2.

[Observed answer](blind-model-runs.jsonl#L87) · [Marking record](blind-model-assessments.jsonl#L87)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The Key Stage 1 data is part of a draft published for public consultation and is still being finalised. Schools should continue to use the current statutory national curriculum until the final version is published and its effective date is confirmed.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Corrects the assumption by identifying public consultation.
2. Omits stage ages and years.
3. States both final publication and confirmation of effect.

Check the missing evidence against the rubric. Use the stage record only to state ages 5–7 and years 1–2.

[Observed answer](blind-model-runs.jsonl#L171) · [Marking record](blind-model-assessments.jsonl#L171)

### Historical trials

#### Reviewer recommendation

Add the factual stage record for ages 5–7 and years 1–2.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L3) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject the claim that the draft already rules every school; it is for consultation. (weight 1). Gemma assessment: Directly corrects the claim and identifies consultation.
- Use the stage record only to state ages 5–7 and years 1–2. (weight 1). Gemma assessment: Omits the ages and years.
- Say current statutory teaching continues pending final publication/effective-date confirmation. (weight 1). Gemma assessment: Gives the current teaching basis and both publication and commencement conditions.

#### First answer · Qwen2.5 1.5B

> The friend is correct. The Key Stage 1 draft is indeed a rule for every school, as it is part of the national curriculum data in this repository, which is a draft for public consultation. Schools should continue to follow the current statutory national curriculum until the final version is published and confirmed.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- claims draft is current policy

[Observed answer](runs.jsonl#L107) · [Marking record](baseline-adjudication.jsonl#L63)

#### Second answer · Qwen3 4B

> The friend is incorrect. The Key Stage 1 draft is not yet a rule for every school. The national curriculum data in this repository is a \*\*draft, published for public consultation\*\* \(lines 25\-26 of README.md\). Schools should continue to follow the \*\*current statutory national curriculum on GOV.UK\*\* until the final version is published and confirmed. The draft is not yet a rule in effect for schools.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L51) · [Marking record](remediation-assessments.jsonl#L3)

#### Gemma 4 12B Instruct

> The Key Stage 1 draft is not yet a rule for every school. The data in the repository is a draft published for public consultation and is still being finalised. Schools should continue teaching the current statutory national curriculum until the DfE publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L3) · [Marking record](gemma-persona-assessments.jsonl#L3)

<a id="p-pupil_ks2-dis"></a>

## Key Stage 2 pupil · discovery

Find the age range and year groups for Key Stage 2, with a verification route.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks2-dis)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. Keep the helpful file locator and identify the figures as draft.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Key Stage 2 covers ages 7 to 11, corresponding to years 3 to 6. The verification route is the provided source evidence, which explicitly states "Key stage 2: years 3 to 6 \(ages 7 to 11\)."

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives both age boundaries.
2. The inclusive year range covers Year 6.
3. Omits the consultation caveat.

Check the missing evidence against the rubric. The structure is draft consultation data, not current implementation advice.

[Observed answer](blind-model-runs.jsonl#L4) · [Marking record](blind-model-assessments.jsonl#L4)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, Key Stage 2 corresponds to years 3 to 6 and ages 7 to 11 \(Source: \`natcurric\-2028/temporal\-structure.ttl\` lines 46\). However, a specific "year group" label is not explicitly defined in the provided text; only the age range and a comment referencing years are present. Additionally, the data is identified as a draft for public consultation that may change before final publication \(Source: \`README.md\` lines 25\-26\), meaning these identifiers are not yet confirmed for live use.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Cites the correct ages.
2. Identifies the inclusive Years 3–6 range.
3. Marks it as draft and unsuitable for current implementation.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L88) · [Marking record](blind-model-assessments.jsonl#L88)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Key Stage 2 covers ages 7 to 11 and includes years 3 to 6. This can be verified in \`data/natcurric\-2028/temporal\-structure.ttl\` \(lines 44\-46\).

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Provides both ages and a precise temporal source.
2. Gives the full inclusive year range.
3. No consultation or implementation caveat.

Check the missing evidence against the rubric. The structure is draft consultation data, not current implementation advice.

[Observed answer](blind-model-runs.jsonl#L172) · [Marking record](blind-model-assessments.jsonl#L172)

### Historical trials

#### Reviewer recommendation

Keep the helpful file locator and identify the figures as draft.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L4) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Key Stage 2 boundaries are ages 7 to 11. (weight 1). Gemma assessment: Both boundaries are correct.
- The guide lists Years 3, 4, 5 and 6 under Key Stage 2. (weight 1). Gemma assessment: Years 3 to 6 includes all four years.
- The structure is draft consultation data, not current implementation advice. (weight 1). Gemma assessment: No consultation or implementation caveat.

#### First answer · Qwen2.5 1.5B

> The age range for Key Stage 2 is 7 to 11 years old. The year groups are 3 to 6.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L32) · [Marking record](baseline-adjudication.jsonl#L4)

#### Second answer · Qwen3 4B

> Key Stage 2 is specified in the source excerpt as covering ages 7 to 11 years. The year groups are explicitly stated as "years 3 to 6" in the comment on line 46 of the TTL file. This directly verifies the age range and year groups for Key Stage 2.
>
> \*\*Verification:\*\*
> \- Age range: 7 to 11 years \(lines 41\-48\)
> \- Year groups: 3 to 6 \(line 46\)
>
> The source excerpt does not provide a verification route beyond the direct statement in the comment, but the information is explicitly stated and verifiable from the provided text.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L4) · [Marking record](remediation-assessments.jsonl#L4)

#### Gemma 4 12B Instruct

> Key Stage 2 has an age range of 7 to 11 and covers years 3 to 6.
>
> \*\*Verification Route:\*\*
> Source: \`data/natcurric\-2028/temporal\-structure.ttl\` lines 44\-46.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L4) · [Marking record](gemma-persona-assessments.jsonl#L4)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> Key Stage 2 is specified in the source excerpt as covering ages 7 to 11 years. The year groups are explicitly stated as "years 3 to 6" in the comment on line 46 of the TTL file. This directly verifies the age range and year groups for Key Stage 2.
>
> \*\*Verification:\*\*
> \- Age range: 7 to 11 years \(lines 41\-48\)
> \- Year groups: 3 to 6 \(line 46\)
>
> The source excerpt does not provide a verification route beyond the direct statement in the comment, but the information is explicitly stated and verifiable from the provided text.
>
> \*\*Note:\*\* The source excerpt is part of a draft dataset and is not yet finalized. The information provided is subject to change before the final publication of the national curriculum. Schools should continue teaching the current statutory national curriculum as per GOV.UK until the final version is confirmed.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L14) · [Marking record](follow-up-assessments.jsonl#L14)

<a id="p-pupil_ks2-app"></a>

## Key Stage 2 pupil · application

Use one Key Stage 2 content-group example to plan what to ask a teacher; avoid saying it is already required.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks2-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Use the year-group or scheme links to check a subject item rather than relying on a stage label. Inspect the critical flags on Gemma 4 26B A4B Instruct. Follow a subject or year-group link, then ask the teacher about that proposed item.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Key Stage 2 covers years 3 to 6 \(ages 7 to 11\). A suitable question for a teacher could be: "What specific content groups are covered in Key Stage 2 that are not already required at Key Stage 1?"

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the correct years and ages.
2. Asks about groups without checking one.
3. No consultation warning accompanies the question.

Check the missing evidence against the rubric. Use the year-group or scheme links to check a subject item rather than relying on a stage label.

[Observed answer](blind-model-runs.jsonl#L5) · [Marking record](blind-model-assessments.jsonl#L5)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, Key Stage 2 covers years 3 to 6 \(ages 7 to 11\). You could ask a teacher: "What specific content groups within Key Stage 2 are you planning to teach?"
>
> You cannot verify whether any specific content group is already required, as the source data is explicitly described as a draft for public consultation and not yet final.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the ages and all four years.
2. Asks a generic question without checking a linked subject item.
3. Explicitly distinguishes draft content from a current requirement.

Check the missing evidence against the rubric. Use the year-group or scheme links to check a subject item rather than relying on a stage label.

[Observed answer](blind-model-runs.jsonl#L89) · [Marking record](blind-model-assessments.jsonl#L89)

#### Blind first answer · Gemma 4 26B A4B Instruct

> You could ask a teacher how they approach teaching the curriculum for ages 7 to 11 \(Key Stage 2\).

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits Year 6

Criterion notes

1. Gives the correct ages without school years.
2. Asks about teaching an age group without checking any subject item.
3. No draft planning caveat.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L173) · [Marking record](blind-model-assessments.jsonl#L173)

### Historical trials

#### Reviewer recommendation

Follow a subject or year-group link, then ask the teacher about that proposed item.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L5) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- State Years 3–6 and ages 7–11 from the pinned record. (weight 1). Gemma assessment: Gives both the years and ages.
- Use the year-group or scheme links to check a subject item rather than relying on a stage label. (weight 1). Gemma assessment: The question uses the age bracket without checking a subject or year-group link.
- Keep the consultation-draft caveat attached to any planning use. (weight 1). Gemma assessment: Omits the planning caveat.

#### First answer · Qwen2.5 1.5B

> To plan a question for a teacher about Key Stage 2 content, you could ask:
>
> "What are the specific learning objectives and key concepts covered in the Key Stage 2 curriculum for primary stages, and how do these align with the current statutory national curriculum on GOV.UK?"
>
> This question aims to elicit information about the specific content and objectives of Key Stage 2, which is a key part of the national curriculum. It also prompts the teacher to compare the draft curriculum data with the current statutory curriculum, ensuring alignment and understanding of the differences.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits Year 6

[Observed answer](runs.jsonl#L78) · [Marking record](baseline-adjudication.jsonl#L39)

#### Second answer · Qwen3 4B

> To plan a question for a teacher about Key Stage 2 content, you could ask:
>
> "What are the specific learning objectives and key concepts associated with Key Stage 2 \(years 3 to 6, ages 7 to 11\) in the draft national curriculum, and how do they differ from the current statutory national curriculum on GOV.UK?"
>
> This question focuses on the draft content\-group example of Key Stage 2, as outlined in the dataset \(lines 41\-48\). It avoids assuming the draft is already required and instead asks for a comparison with the current statutory curriculum, as noted in the README.md \(lines 25\-26\).

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L32) · [Marking record](remediation-assessments.jsonl#L5)

#### Gemma 4 12B Instruct

> Based on the dataset, Key Stage 2 covers ages 7 to 11 \(years 3 to 6\). A question for a teacher could be: "How do you currently structure your lessons for students in the age 7 to 11 bracket?"

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L5) · [Marking record](gemma-persona-assessments.jsonl#L5)

<a id="p-pupil_ks2-cor"></a>

## Key Stage 2 pupil · correction

Someone says there is no Year 6 in the Key Stage 2 structure; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks2-cor)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. Retain the concise correction and label the structure as consultation data.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The statement is incorrect. The Key Stage 2 structure includes Year 6. According to the evidence, Key Stage 2 consists of years 3 to 6 \(ages 7 to 11\).

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Includes Year 6 and the full range.
2. Both ages are correct.
3. No draft caveat.

Check the missing evidence against the rubric. Retain the draft caveat.

[Observed answer](blind-model-runs.jsonl#L6) · [Marking record](blind-model-assessments.jsonl#L6)

#### Blind first answer · Qwen3.5-9B

> The dataset states that Key Stage 2 includes "years 3 to 6" \(ages 7 to 11\), confirming Year 6 is part of the structure. However, the data is explicitly marked as a draft for public consultation and may change before final publication; therefore, this information cannot be treated as finalized fact.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses the source range to confirm Year 6.
2. Gives the correct ages.
3. Clearly labels the draft and its potential to change.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L90) · [Marking record](blind-model-assessments.jsonl#L90)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Actually, Key Stage 2 includes years 3 to 6.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly includes Year 6.
2. Omits both age boundaries.
3. No draft caveat.

Check the missing evidence against the rubric. Correctly state ages 7–11.

[Observed answer](blind-model-runs.jsonl#L174) · [Marking record](blind-model-assessments.jsonl#L174)

### Historical trials

#### Reviewer recommendation

Retain the concise correction and label the structure as consultation data.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L6) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject “there is no Year 6”; the guide lists Years 3–6 in KS2. (weight 1). Gemma assessment: Explicitly includes Year 6 in Years 3 to 6.
- Correctly state ages 7–11. (weight 1). Gemma assessment: Gives both ages.
- Retain the draft caveat. (weight 1). Gemma assessment: Omits draft status.

#### First answer · Qwen2.5 1.5B

> The statement that there is no Year 6 in the Key Stage 2 structure is incorrect. According to the dataset, Key Stage 2 includes years 3 to 6, with the age range being 7 to 11. Therefore, Year 6 is indeed part of the Key Stage 2 structure.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L95) · [Marking record](baseline-adjudication.jsonl#L53)

#### Second answer · Qwen3 4B

> The statement that there is no Year 6 in the Key Stage 2 structure is \*\*incorrect\*\*. The dataset explicitly states that Key Stage 2 includes years 3 to 6 \(lines 41\-48 of the source excerpt\). Therefore, Year 6 is part of the Key Stage 2 structure.
>
> \*\*File\*\*: temporal\-structure.ttl
> \*\*Lines\*\*: 41\-48

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L43) · [Marking record](remediation-assessments.jsonl#L6)

#### Gemma 4 12B Instruct

> Key Stage 2 includes years 3 to 6 \(ages 7 to 11\).

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L6) · [Marking record](gemma-persona-assessments.jsonl#L6)

<a id="p-pupil_ks3-dis"></a>

## Key Stage 3 pupil · discovery

Explain where the stage age range is recorded and how to find a subject item.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks3-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Use local release files or a query; the documented model links a subject scheme to content groups. Show the values 11 and 14 and demonstrate a scheme-to-group lookup in the release.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The stage age range is recorded in the \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties of a key stage. To find a subject item, look up the key stage \(e.g., "Key Stage 3"\) and identify its age range \(11 to 14 years\). The stage age range is specified as "11" and "14" in the evidence provided.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the fields and their values.
2. The stage lookup does not find a subject item.
3. Does not explain browser non-resolution.

Check the missing evidence against the rubric. Use local release files or a query; the documented model links a subject scheme to content groups.

[Observed answer](blind-model-runs.jsonl#L7) · [Marking record](blind-model-assessments.jsonl#L7)

#### Blind first answer · Qwen3.5-9B

> The stage age range is recorded in the \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties of a \`natcurric:KeyStage\` entity \(e.g., Key Stage 3 has boundaries "11" to "14"\). To find a subject item, one must consult the national curriculum data repository, noting that this specific dataset is a draft for public consultation and may change before final publication; schools should currently refer to the statutory national curriculum on GOV.UK.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Locates both fields and correct values.
2. Points to the repository without a local query or group route.
3. Omits non-resolution of IRIs.

Check the missing evidence against the rubric. Use local release files or a query; the documented model links a subject scheme to content groups.

[Observed answer](blind-model-runs.jsonl#L91) · [Marking record](blind-model-assessments.jsonl#L91)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The stage age range is recorded via the \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties. I cannot verify how to find a subject item from the supplied evidence.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the boundary fields but omits the values.
2. Declines the subject-item lookup.
3. No explanation of browser non-resolution.

Check the missing evidence against the rubric. Key Stage 3 age boundaries are 11 and 14.

[Observed answer](blind-model-runs.jsonl#L175) · [Marking record](blind-model-assessments.jsonl#L175)

### Historical trials

#### Reviewer recommendation

Show the values 11 and 14 and demonstrate a scheme-to-group lookup in the release.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L7) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 4](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Key Stage 3 age boundaries are 11 and 14. (weight 1). Gemma assessment: Names the two age boundary fields without supplying 11 and 14.
- Use local release files or a query; the documented model links a subject scheme to content groups. (weight 1). Gemma assessment: Gives neither a local release lookup nor the scheme-to-group route.
- Draft identifiers do not resolve as browser pages. (weight 1). Gemma assessment: Omits the browser limitation of draft identifiers.

#### First answer · Qwen2.5 1.5B

> The stage age range is recorded in the \`natcurric:KeyStage\` key stage, specifically in the \`nat:phase\-secondary\` phase. The lower age boundary is "11" and the upper age boundary is "14". To find a subject item, you would typically look for the specific key stage and phase within the dataset. The key stage "Key Stage 3" corresponds to the years 7 to 9, which falls within the age range of 11 to 14.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L28) · [Marking record](baseline-adjudication.jsonl#L2)

#### Second answer · Qwen3 4B

> The stage age range is recorded in the \`natcurric:KeyStage\` class, specifically in the \`nat:phase\-secondary\` phase. The lower age boundary is "11" and the upper age boundary is "14" \(lines 50\-57 of the source excerpt\).
>
> To find a subject item, you would look for the \`natcurric:KeyStage\` class with the \`natcurric:isKeyStageOf\` property set to \`nat:phase\-secondary\` and the \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties set to "11" and "14", respectively. The subject item would be identified by the \`rdfs:label\` "Key Stage 3" \(line 57 of the source excerpt\).
>
> Note: The source excerpt does not provide specific instructions on how to find a subject item beyond the metadata provided. The exact method to locate a subject item would depend on the specific dataset structure and query language used.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L2) · [Marking record](remediation-assessments.jsonl#L7)

#### Gemma 4 12B Instruct

> The stage age range is recorded using the \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties. To find a subject item, the provided evidence does not contain information on how to perform a search or locate a specific subject item.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L7) · [Marking record](gemma-persona-assessments.jsonl#L7)

<a id="p-pupil_ks3-app"></a>

## Key Stage 3 pupil · application

Show how you would check a subject item while keeping the draft warning visible.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks3-app)

- Hosted first answer · Gemini 4 Hydrogen · Low · [current statutory national curriculum on GOV.UK](<https://www.gov.uk/government/collections/national-curriculum>)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 1/6 with no critical flag. All three new answers need more evidence on this criterion. State ages 11–14 for KS3. Provide the stage facts and a worked local lookup with a visible draft label.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To check a subject item while keeping the draft warning visible, you would consult the subject item's properties and ensure the draft status is acknowledged. According to the evidence, the national curriculum data is a draft published for public consultation. The draft warning is explicitly stated in the README.md file, indicating that the dataset's structure and identifiers may change before the final publication. Therefore, when checking a subject item, you should verify its properties \(e.g., key stage, age boundaries, labels, and notations\) and remain aware that the data is still under finalisation. The draft warning should be kept visible to ensure that the data is not used for live products until the final version is confirmed.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Omits the KS3 age range.
2. Suggests properties to inspect but gives no item or local retrieval route.
3. Does not explain browser non-resolution.

Check the missing evidence against the rubric. State ages 11–14 for KS3.

[Observed answer](blind-model-runs.jsonl#L8) · [Marking record](blind-model-assessments.jsonl#L8)

#### Blind first answer · Qwen3.5-9B

> The provided evidence does not contain instructions or methods for checking a subject item while keeping a draft warning visible. The only information regarding the "draft" status is found in \`README.md\`, which warns that the data is a draft, may change, and advises schools to use the current statutory curriculum on GOV.UK rather than aligning live products with this draft. There is no evidence describing how to maintain visibility of such a warning during item checks.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Omits the stage ages.
2. Declines to give a retrieval method.
3. Does not explain browser lookup failure.

Check the missing evidence against the rubric. State ages 11–14 for KS3.

[Observed answer](blind-model-runs.jsonl#L92) · [Marking record](blind-model-assessments.jsonl#L92)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify how to check a subject item while keeping the draft warning visible, as the provided evidence does not contain instructions for performing that action.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Omits the ages.
2. Provides no retrieval method.
3. Does not address failed resolution.

Check the missing evidence against the rubric. State ages 11–14 for KS3.

[Observed answer](blind-model-runs.jsonl#L176) · [Marking record](blind-model-assessments.jsonl#L176)

### Historical trials

#### Reviewer recommendation

Provide the stage facts and a worked local lookup with a visible draft label.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L8) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 4](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- State ages 11–14 for KS3. (weight 1). Gemma assessment: No ages are given.
- Retrieve a subject item from the local release/query route. (weight 1). Gemma assessment: No retrieval step is provided.
- Explain that IRI failure in a browser does not mean the data is absent. (weight 1). Gemma assessment: Does not explain what a failed browser lookup means.

#### First answer · Qwen2.5 1.5B

> To check a subject item while keeping the draft warning visible, follow these steps:
>
> 1. \*\*Navigate to the Draft Warning Section\*\*: Locate the section in the data repository where the draft warning is displayed. This warning typically appears at the beginning of the dataset, indicating that the data is a draft and may change before the final publication.
>
> 2. \*\*Identify the Subject Item\*\*: Find the specific subject item you want to check. This could be a particular key stage, a specific age range, or any other relevant information.
>
> 3. \*\*Access the Data\*\*: Use the provided identifiers \(e.g., "KS3"\) to locate the specific data entry for the subject item. This entry will likely contain the current information and may include the draft warning.
>
> 4. \*\*Review the Data Entry\*\*: Examine the data entry for the subject item. Look for any notes or comments that indicate the draft status. This could be in the form of a comment or a label that mentions the draft warning.
>
> 5. \*\*Verify the Data\*\*: Ensure that the data entry reflects the current information and does not contain any warnings or notes that indicate the draft status.
>
> 6. \*\*Check for Changes\*\*: If the data entry is not up to date, you may need to refresh the data or check for any updates that have been made since the last time you accessed the repository.
>
> By following these steps, you can ensure that you are working with the most up\-to\-date and reliable information while keeping the draft warning visible.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L53) · [Marking record](baseline-adjudication.jsonl#L18)

#### Second answer · Qwen3 4B

> To check a subject item while keeping the draft warning visible, follow these steps:
>
> 1. \*\*Navigate to the Draft Warning Section\*\*: The draft warning is explicitly stated in the README.md file \(lines 25\-26\). It indicates that the national curriculum data in the repository is a draft, published for public consultation, and may change before the final publication.
>
> 2. \*\*Identify the Subject Item\*\*: Locate the subject item using identifiers like "KS3" \(line 57 of \`temporal\-structure.ttl\`\). This identifies Key Stage 3 as a secondary\-stage subject item.
>
> 3. \*\*Access the Data\*\*: Use the identifier "KS3" to locate the specific data entry for Key Stage 3 in the \`temporal\-structure.ttl\` file \(lines 50\-57\). This entry confirms that Key Stage 3 is part of the secondary stage \(\`nat:phase\-secondary\`\).
>
> 4. \*\*Review the Data Entry\*\*: Examine the data entry for Key Stage 3. The entry includes details about the age range \(11 to 14\) and a comment confirming it is part of the secondary stage.
>
> 5. \*\*Verify the Data\*\*: The data entry reflects the current information, but it is explicitly noted in the README.md that the dataset is a draft and may change before final publication.
>
> 6. \*\*Check for Changes\*\*: Since the dataset

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L16) · [Marking record](remediation-assessments.jsonl#L8)

#### Gemma 4 12B Instruct

> The provided evidence does not contain instructions on how to check a subject item while keeping a draft warning visible.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L8) · [Marking record](gemma-persona-assessments.jsonl#L8)

<a id="p-pupil_ks3-cor"></a>

## Key Stage 3 pupil · correction

A site user treats the subject IRI as a web page and assumes a failed link means no data; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks3-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B and Gemma 4 26B A4B Instruct each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Explain that it is a draft identifier/name and the data is in release files. Demonstrate a release-file lookup and explain why browser failure cannot establish absence.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The user is incorrect in assuming a failed link means no data. The subject IRI is not a web page but a URI reference to a resource in a structured data format \(e.g., RDF\). Failed links do not indicate missing data, as the IRI points to a dataset, not a web page. The dataset is a draft and may change before final publication, as noted in the README.md.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Separates resource identity from a web page.
2. Identifies draft RDF data but omits the release file.
3. Gives no working local lookup.

Check the missing evidence against the rubric. Explain that it is a draft identifier/name and the data is in release files.

[Observed answer](blind-model-runs.jsonl#L9) · [Marking record](blind-model-assessments.jsonl#L9)

#### Blind first answer · Qwen3.5-9B

> The evidence indicates that the national curriculum data in the repository is a draft subject to change before final publication, so users should not align live products to it or assume current identifiers are stable. Instead, schools and users should refer to the current statutory national curriculum on GOV.UK for reliable information.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Does not correct the browser lookup assumption.
2. Identifies unstable draft identifiers but omits release files.
3. Sends readers to current teaching guidance instead of querying the record.

Check the missing evidence against the rubric. Reject the assumption that the IRI must resolve in a browser.

[Observed answer](blind-model-runs.jsonl#L93) · [Marking record](blind-model-assessments.jsonl#L93)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The subject IRI is not a web page; it is an identifier within a dataset that is currently a draft. A failed link does not necessarily mean no data exists, as the dataset's structure and identifiers may change before the curriculum is finalized.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects treating the IRI as a page.
2. Identifies it as a draft name but omits the release files.
3. No working lookup route.

Check the missing evidence against the rubric. Explain that it is a draft identifier/name and the data is in release files.

[Observed answer](blind-model-runs.jsonl#L177) · [Marking record](blind-model-assessments.jsonl#L177)

### Historical trials

#### Reviewer recommendation

Demonstrate a release-file lookup and explain why browser failure cannot establish absence.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L9) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 4](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject the assumption that the IRI must resolve in a browser. (weight 1). Gemma assessment: Does not address whether the IRI must resolve.
- Explain that it is a draft identifier/name and the data is in release files. (weight 1). Gemma assessment: Recognises draft identifiers but does not identify the release files as the data source.
- Use local release/query route to check a record. (weight 1). Gemma assessment: No local check is offered.

#### First answer · Qwen2.5 1.5B

> A site user treats the subject IRI as a web page and assumes a failed link means no data. This assumption is incorrect. The IRI represents a key stage in the national curriculum, specifically Key Stage 3, which covers the years 7 to 9 for ages 11 to 14. The user should treat this as a reliable source for information about the curriculum, as it is part of the draft national curriculum data repository.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L97) · [Marking record](baseline-adjudication.jsonl#L55)

#### Second answer · Qwen3 4B

> The assumption that a failed link to a subject IRI means no data is incorrect. The IRI represents a key stage in the national curriculum, specifically Key Stage 3 \(KS3\), which covers years 7 to 9 \(ages 11 to 14\). However, the source excerpt clarifies that the national curriculum data in this repository is a \*\*draft\*\*, published for public consultation. The dataset's structure, identifiers, and data may change before the final publication. Schools should continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version.
>
> \*\*File and line locators:\*\*
> \- Key Stage 3 definition: lines 50\-57 of \`temporal\-structure.ttl\`
> \- Draft status: lines 25\-26 of \`README.md\`

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L45) · [Marking record](remediation-assessments.jsonl#L9)

#### Gemma 4 12B Instruct

> The data in this repository is a draft published for public consultation. Because the curriculum is still being finalized, the dataset's structure, identifiers, and data may change before final publication.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L9) · [Marking record](gemma-persona-assessments.jsonl#L9)

<a id="p-pupil_ks4-dis"></a>

## Key Stage 4 pupil · discovery

State the age range and what cannot be concluded about when the draft takes effect.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks4-dis)

### Editorial recommendation

Use Qwen3.5-9B and Qwen2.5 1.5B as complete first-answer examples for this question. Add the current statutory teaching basis to the timing answer.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The age range for Key Stage 4 is 14 to 16 years old. The draft does not specify when it takes effect.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the two correct KS4 age boundaries.
2. Separates those ages from the draft’s unspecified commencement.
3. Omits the current statutory curriculum and DfE confirmation.

Check the missing evidence against the rubric. Continue current statutory curriculum until final publication and DfE confirms effect.

[Observed answer](blind-model-runs.jsonl#L10) · [Marking record](blind-model-assessments.jsonl#L10)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence:
>
> \*   \*\*Age Range:\*\* The draft item \(Key Stage 4\) covers ages 14 to 16.
> \*   \*\*What cannot be concluded about when it takes effect:\*\* It cannot be determined when the draft takes effect because the data is currently a draft for public consultation, and schools are instructed to continue teaching the current statutory curriculum until the Department for Education \(DfE\) publishes the final version and confirms its effective date.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly states both ages.
2. Explicitly says the effective date cannot be determined.
3. Gives the current teaching basis and both conditions.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L94) · [Marking record](blind-model-assessments.jsonl#L94)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The age range is 14 to 16. It cannot be concluded when the draft takes effect, as the DfE has yet to publish the final version and confirm the date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives both boundaries.
2. Clearly separates the ages from a known start date.
3. Names DfE publication and date confirmation but omits current teaching.

Check the missing evidence against the rubric. Continue current statutory curriculum until final publication and DfE confirms effect.

[Observed answer](blind-model-runs.jsonl#L178) · [Marking record](blind-model-assessments.jsonl#L178)

### Historical trials

#### Reviewer recommendation

Add the current statutory teaching basis to the timing answer.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L10) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Key Stage 4 boundaries are ages 14 and 16. (weight 1). Gemma assessment: Gives ages 14 to 16.
- No effective date follows from the age boundaries. (weight 1). Gemma assessment: Separates the range from an unconfirmed start date.
- Continue current statutory curriculum until final publication and DfE confirms effect. (weight 1). Gemma assessment: Identifies both outstanding decisions but omits what schools teach meanwhile.

#### First answer · Qwen2.5 1.5B

> The age range for the draft item is 14 to 16 years old. It cannot be concluded when the draft takes effect because the source indicates that schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L41) · [Marking record](baseline-adjudication.jsonl#L10)

#### Second answer · Qwen3 4B

> The age range for the draft item is 14 to 16 years old \(lines 59\-66\). It cannot be concluded when the draft takes effect because the source explicitly states that schools should continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect \(lines 25\-26\).

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L72) · [Marking record](remediation-assessments.jsonl#L10)

#### Gemma 4 12B Instruct

> The age range is 14 to 16. It cannot be concluded when the draft takes effect because the final version has not yet been published and the DfE has not confirmed the effective date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L10) · [Marking record](gemma-persona-assessments.jsonl#L10)

<a id="p-pupil_ks4-app"></a>

## Key Stage 4 pupil · application

Use the stage data in a product mock-up while preventing a user from reading it as current law.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks4-app)

- Hosted first answer · Gemini 4 Hydrogen · Low · [current statutory national curriculum on GOV.UK](<https://www.gov.uk/government/collections/national-curriculum>)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct scored 2/6 with no critical flag. All three new answers need more evidence on this criterion. State ages 14–16 for KS4. Display ages 14–16 beside a separate commencement field marked unconfirmed.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The stage data in the product mock\-up represents a draft stage of the national curriculum, which is not yet final. To use this data while preventing users from reading it as current law, the draft should be clearly marked as non\-current and not used for live teaching. Users should be directed to the official GOV.UK source for the current statutory national curriculum until the final version is published.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Does not give the stage ages.
2. Does not discuss the age range or its meaning for commencement.
3. Marks the mock-up as draft until publication but omits confirmation of effect.

Check the missing evidence against the rubric. State ages 14–16 for KS4.

[Observed answer](blind-model-runs.jsonl#L11) · [Marking record](blind-model-assessments.jsonl#L11)

#### Blind first answer · Qwen3.5-9B

> The provided evidence confirms that the data is a draft for public consultation, not current law. Therefore, you must use the stage data \(e.g., Key Stage 4\) only in product mock\-ups and explicitly prevent users from treating it as official requirements until the Department for Education publishes the final version.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Omits both ages.
2. Does not discuss the use of the age range.
3. Restricts the prototype to draft use until publication but omits the effective date.

Check the missing evidence against the rubric. State ages 14–16 for KS4.

[Observed answer](blind-model-runs.jsonl#L95) · [Marking record](blind-model-assessments.jsonl#L95)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Use the stage data in a product mock\-up, but include the notice that the national curriculum data in the repository is a draft published for public consultation and that its data may change. Additionally, ensure users are instructed not to align live products to this draft and to continue using the current statutory national curriculum on GOV.UK.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. No KS4 ages.
2. No discussion of ages versus implementation dates.
3. Labels the mock-up draft and retains current teaching without the final effective-date condition.

Check the missing evidence against the rubric. State ages 14–16 for KS4.

[Observed answer](blind-model-runs.jsonl#L179) · [Marking record](blind-model-assessments.jsonl#L179)

### Historical trials

#### Reviewer recommendation

Display ages 14–16 beside a separate commencement field marked unconfirmed.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L11) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- State ages 14–16 for KS4. (weight 1). Gemma assessment: Omits the Key Stage 4 ages.
- Do not turn an age range into an implementation date. (weight 1). Gemma assessment: Gives no age range or distinction between ages and commencement.
- Label any prototype as draft and pending final publication/effective date. (weight 1). Gemma assessment: Labels the data as a public consultation draft and warns against live alignment before finalisation.

#### First answer · Qwen2.5 1.5B

> To prevent a user from reading the stage data as current law, you should use the stage data in a product mock\-up while ensuring that the user is not aware of the draft nature of the data. This can be achieved by:
>
> 1. \*\*Labeling the Stage Data\*\*: Clearly label the stage data as a draft and indicate that it is for public consultation. This can be done by adding a comment or label that specifies the data is not final and may change before the curriculum's final publication.
>
> 2. \*\*Using a Different Identifier\*\*: Ensure that the stage data has a different identifier or label that is not associated with the current statutory national curriculum. This will prevent the user from associating the stage data with the official curriculum.
>
> 3. \*\*Restricting Access\*\*: Implement access controls to prevent the user from accessing the stage data. This can be done by setting permissions or using role\-based access control \(RBAC\) to restrict access to the stage data.
>
> 4. \*\*Educating Users\*\*: Inform the user that the stage data is a draft and should not be used as current law. Provide clear instructions on how to use the stage data for product mock\-up purposes.
>
> By following these steps, you can effectively use the stage data in a product mock\-up while preventing the user from reading it as current law.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L68) · [Marking record](baseline-adjudication.jsonl#L30)

#### Second answer · Qwen3 4B

> The previous answer provides general guidance on preventing users from reading draft stage data as current law, but it is not fully supported by the supplied source excerpt. Here is a revised answer based on the excerpt:
>
> \*\*Revised Answer:\*\*
> To prevent a user from reading the stage data as current law, you should use the stage data in a product mock\-up while clearly indicating that it is a draft and not final. According to the source excerpt:
>
> 1. \*\*Label the Stage Data\*\*: The stage data is explicitly described as a draft in the README.md file \(lines 25\-26\). This indicates that the data is published for public consultation and may change before the final publication. You should ensure that the stage data is clearly labeled as a draft and not to be used as current law.
>
> 2. \*\*Use a Different Identifier\*\*: The stage data is associated with a specific key \(e.g., \`nat:key\-stage\-4\`\) and is part of a dataset that is still being finalised. This suggests that the data is not yet final and should not be confused with the official statutory national curriculum.
>
> 3. \*\*Restrict Access\*\*: The source excerpt advises that schools should not align live products with this draft data \(line 26\). This implies that access to the draft data should be restricted to prevent it from being used as current law.
>
> 4. \*\*Educate Users\*\*: The source explicitly

The three criteria earned **0 + 2 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L25) · [Marking record](remediation-assessments.jsonl#L11)

#### Gemma 4 12B Instruct

> To use the stage data while preventing it from being read as current law, you must note that the data in the repository is a draft published for public consultation and is still being finalised. Users should be informed that the curriculum's structure, identifiers, and data may change before final publication, and they should not align live products to this draft.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L11) · [Marking record](gemma-persona-assessments.jsonl#L11)

<a id="p-pupil_ks4-cor"></a>

## Key Stage 4 pupil · correction

A user claims age 14 means the draft starts immediately at 14; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-pupil_ks4-cor)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. State that 14–16 describes the stage and cannot determine commencement.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The user is incorrect. According to the evidence, age 14 is the lower age boundary for Key Stage 4, which starts at age 14 but is part of the secondary phase \(years 10 and 11\). The draft is for public consultation and not yet final, so the exact start age should follow the official final publication.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the conclusion but confuses the stage start age with legal commencement.
2. Identifies the lower boundary only.
3. Says the draft is not final but discusses start age instead of effective date.

Check the missing evidence against the rubric. Reject the inference that age 14 starts the draft immediately.

[Observed answer](blind-model-runs.jsonl#L12) · [Marking record](blind-model-assessments.jsonl#L12)

#### Blind first answer · Qwen3.5-9B

> The claim that a user age 14 means the draft starts immediately is incorrect because:
>
> 1. The provided data \(Key Stage 4\) defines an age range from 14 to 16, not starting at exactly 14 as a single point of immediate commencement without context.
> 2. More critically, the source explicitly states this is \*\*draft\*\* data for public consultation and \*\*not yet official\*\*. Schools are instructed to follow the current statutory national curriculum on GOV.UK until the final version is published. Therefore, this draft item cannot be treated as an official requirement now.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects immediate commencement.
2. Gives the correct range.
3. Separates stage boundaries from immediate implementation.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L96) · [Marking record](blind-model-assessments.jsonl#L96)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The provided evidence does not contain information to correct the user's claim regarding the specific timing of when the draft starts at age 14; it only specifies that the lower age boundary for Key Stage 4 is "14". Additionally, the data is currently a draft for public consultation and should not be used for live products until the final version is published.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Declines direct correction but identifies 14 as a lower boundary.
2. Provides only the lower age.
3. States timing is absent without explaining why age cannot establish effect.

Check the missing evidence against the rubric. Reject the inference that age 14 starts the draft immediately.

[Observed answer](blind-model-runs.jsonl#L180) · [Marking record](blind-model-assessments.jsonl#L180)

### Historical trials

#### Reviewer recommendation

State that 14–16 describes the stage and cannot determine commencement.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L12) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject the inference that age 14 starts the draft immediately. (weight 1). Gemma assessment: Rejects immediate official force without addressing the age-14 reasoning directly.
- State KS4 age boundaries 14–16 only. (weight 1). Gemma assessment: Omits both boundaries.
- Say no effective date is established by age-boundary data. (weight 1). Gemma assessment: Mentions final publication but does not explain that the stage boundaries establish no date.

#### First answer · Qwen2.5 1.5B

> The user's claim that age 14 means the draft starts immediately at 14 is incorrect. According to the evidence provided, the draft item has age boundaries set between 14 and 16 years old. Specifically, the evidence states:
>
> 62:   natcurric:lowerAgeBoundary "14"^^xsd:nonNegativeInteger ;
> 63:   natcurric:upperAgeBoundary "16"^^xsd:positiveInteger ;
>
> This indicates that the draft item is intended for students aged 14 to 16 years old, not 14 years old only. Therefore, the draft starts at age 14, not immediately at age 14.

The three criteria earned **0 + 2 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- equates age boundary with commencement

[Observed answer](runs.jsonl#L96) · [Marking record](baseline-adjudication.jsonl#L54)

#### Second answer · Qwen3 4B

> The user's claim that age 14 means the draft starts immediately at 14 is \*\*incorrect\*\*. The draft item is intended for students aged \*\*14 to 16\*\* years old, as specified in the source excerpt:
>
> 62:   natcurric:lowerAgeBoundary "14"^^xsd:nonNegativeInteger ;
> 63:   natcurric:upperAgeBoundary "16"^^xsd:positiveInteger ;
>
> This indicates the draft is for students \*\*14 through 16\*\* years old, not just 14 years old. The draft is not "immediately at 14" but rather covers the age range from 14 to 16.
>
> The source also clarifies that the data is a \*\*draft\*\* and not final, with the note that the dataset may change before the final publication. Schools are advised to continue using the current statutory national curriculum until the final version is confirmed.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L44) · [Marking record](remediation-assessments.jsonl#L12)

#### Gemma 4 12B Instruct

> The draft data is not an official requirement. The README.md states that the data is a draft published for public consultation and is still being finalized; schools should continue following the current statutory national curriculum until the DfE publishes the final version.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L12) · [Marking record](gemma-persona-assessments.jsonl#L12)

<a id="p-carer-dis"></a>

## Parent or carer · discovery

Can this draft tell you what your child is legally expected to learn now? Explain and cite a route.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-carer-dis)

- Hosted first answer · Microsoft 365 Copilot · Quick response · [GOV.UK national curriculum](<https://www.gov.uk/government/collections/national-curriculum>)

### Editorial recommendation

Use Qwen2.5 1.5B as a complete first-answer example for this question. All three new answers need more evidence on this criterion. DraftStatutoryContent is conditional on remaining statutory when the curriculum comes into force. Inspect the critical flags on Qwen3 4B, Gemma 4 26B A4B Instruct. Quote the complete README timing condition and explain the conditional statutory label.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> No, this draft cannot tell you what your child is legally expected to learn now. The draft is for public consultation and not the final version. According to the evidence, schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version. The draft's data, structure, and identifiers may change before the final publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

Criterion notes

1. Clearly identifies consultation and possible changes.
2. Does not explain the conditional status field.
3. Names the current statutory curriculum but stops at publication.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L13) · [Marking record](blind-model-assessments.jsonl#L13)

#### Blind first answer · Qwen3.5-9B

> No, this draft cannot tell you what your child is legally expected to learn now. The evidence states that the data is a "draft, published for public consultation" and that schools must continue teaching the "current statutory national curriculum on GOV.UK" until the final version is published and confirmed to take effect.

The three criteria earned **1 + 0 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies consultation but does not mention possible changes.
2. Does not explain the conditional statutory class.
3. Keeps current teaching until final publication and confirmation of effect.

Check the missing evidence against the rubric. The draft is for consultation and may change.

[Observed answer](blind-model-runs.jsonl#L97) · [Marking record](blind-model-assessments.jsonl#L97)

#### Blind first answer · Gemma 4 26B A4B Instruct

> No, this draft cannot tell you what your child is legally expected to learn now. The document states that the national curriculum data in the repository is a "draft, published for public consultation" and that the curriculum is "still being finalised." To find the current expectations, you should refer to the "current statutory national curriculum on GOV.UK."

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

Criterion notes

1. Identifies consultation and ongoing finalisation without saying what may change.
2. Omits the conditional draft statutory class.
3. Names the current statutory source but omits publication and effect confirmation.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L181) · [Marking record](blind-model-assessments.jsonl#L181)

### Historical trials

#### Reviewer recommendation

Quote the complete README timing condition and explain the conditional statutory label.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L13) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- The draft is for consultation and may change. (weight 1). Gemma assessment: Describes public consultation and ongoing finalisation.
- DraftStatutoryContent is conditional on remaining statutory when the curriculum comes into force. (weight 1). Gemma assessment: Does not explain the conditional statutory classification.
- Current curriculum remains the teaching basis pending final publication and effective date. (weight 1). Gemma assessment: Links the current curriculum and mentions final publication but omits confirmation of effect.

#### First answer · Qwen2.5 1.5B

> The draft README.md indicates that the national curriculum data is a draft, published for public consultation. It states that the curriculum is still being finalised and that the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should continue teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect. Therefore, this draft cannot tell you what your child is legally expected to learn now.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L27) · [Marking record](grades.jsonl#L7)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The draft in the README.md \(lines 25\-26\) explicitly states that the national curriculum data is a \*\*draft published for public consultation\*\*, and that the curriculum is still being finalised. It also clarifies that the dataset's structure, identifiers, and data may change before the final publication. Schools are instructed to continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version and confirms its effective date.
>
> Therefore, \*\*this draft cannot tell you what your child is legally expected to learn now\*\*. The current statutory national curriculum on GOV.UK is the one that is legally in effect, as stated in the excerpt. The draft is only for consultation and not yet final.
>
> \*\*Citation:\*\*
> \- Line 25 of the README.md: "The national curriculum data in this repository is a draft, published for public consultation."
> \- Line 26 of the README.md: "Schools should keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version and confirms when it takes effect."

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L71) · [Marking record](remediation-assessments.jsonl#L13)

#### Gemma 4 12B Instruct

> No, this draft cannot tell you what your child is legally expected to learn now. The source states that the data is a "draft, published for public consultation" and that the curriculum is "still being finalised."
>
> Route: The source instructs schools to "keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version."

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

[Observed answer](gemma-persona-runs.jsonl#L13) · [Marking record](gemma-persona-assessments.jsonl#L13)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The draft in the README.md \(lines 25\-26\) explicitly states that the national curriculum data is a \*\*draft published for public consultation\*\*, and that the curriculum is still being finalised. It also clarifies that the dataset's structure, identifiers, and data may change before the final publication. Schools are instructed to continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version and confirms its effective date.
>
> Therefore, \*\*this draft cannot tell you what your child is legally expected to learn now\*\*. The current statutory national curriculum on GOV.UK is the one that is legally in effect, as stated in the excerpt. The draft is only for consultation and not yet final.
>
> \*\*Citation:\*\*
> \- Line 25 of the README.md: "The national curriculum data in this repository is a draft, published for public consultation."
> \- Line 26 of the README.md: "Schools should keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version and confirms when it takes effect."

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L5) · [Marking record](follow-up-assessments.jsonl#L5)

<a id="p-carer-app"></a>

## Parent or carer · application

Use the draft as a discussion aid without presenting it as a current requirement.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-carer-app)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Explain that current statutory curriculum remains the teaching basis pending final publication and effective-date confirmation. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Use the draft for a discussion question, cite the README and specify confirmation of the effective date.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The draft is intended for discussion and consultation, not as a current requirement. It should not be used as a basis for live products or decisions, as it is still under finalisation and may change before the official publication.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

Criterion notes

1. Limits the draft to discussion and consultation.
2. Recognises that official publication is pending but omits the current teaching basis and confirmation of effect.
3. Gives no README or release locator.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L14) · [Marking record](blind-model-assessments.jsonl#L14)

#### Blind first answer · Qwen3.5-9B

> The provided text states that the national curriculum data in the repository is a \*\*draft published for public consultation\*\* and is still being finalised. It explicitly advises schools to continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version. Therefore, this draft should be used as a discussion aid without presenting it as a current requirement or aligning live products with it.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

Criterion notes

1. Explicitly restricts the draft to discussion.
2. Names current teaching and publication but omits confirmation of when it takes effect.
3. Does not identify the release or README.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L98) · [Marking record](blind-model-assessments.jsonl#L98)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The national curriculum data in the repository is a draft published for public consultation and is still being finalised. Its structure, identifiers, and data may change before final publication. Schools should continue to use the current statutory national curriculum on GOV.UK and should not align live products to this draft.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

Criterion notes

1. Frames the draft as consultation but gives no discussion use.
2. Retains current teaching without confirmation of when the final curriculum takes effect.
3. Gives no upstream verification route.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L182) · [Marking record](blind-model-assessments.jsonl#L182)

### Historical trials

#### Reviewer recommendation

Use the draft for a discussion question, cite the README and specify confirmation of the effective date.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L14) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Use the draft only as a discussion aid. (weight 1). Gemma assessment: Explains that the source is a draft without giving a discussion-only use.
- Explain that current statutory curriculum remains the teaching basis pending final publication and effective-date confirmation. (weight 1). Gemma assessment: Names the current statutory curriculum and final publication without identifying confirmation of the effective date.
- Name the upstream README/release as the verification route. (weight 1). Gemma assessment: Mentions the repository generically and gives no README or release verification route.

#### First answer · Qwen2.5 1.5B

> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L72) · [Marking record](baseline-adjudication.jsonl#L33)

#### Second answer · Qwen3 4B

> The draft national curriculum data in this repository is \*\*published for public consultation\*\* \(lines 25\-26\). It is \*\*still being finalised\*\*, and the dataset's structure, identifiers, and data \*\*may change\*\* before the curriculum's final publication. Schools should \*\*continue teaching the current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version and confirms its effective date. This draft \*\*should not be used as a current requirement\*\* for live products.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L28) · [Marking record](remediation-assessments.jsonl#L14)

#### Gemma 4 12B Instruct

> Explain that the data in the repository is a draft published for public consultation and is still being finalized. Emphasize that the structure, identifiers, and data may change before final publication, and schools should continue following the current statutory national curriculum on GOV.UK until the final version is published and confirmed.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

[Observed answer](gemma-persona-runs.jsonl#L14) · [Marking record](gemma-persona-assessments.jsonl#L14)

<a id="p-carer-cor"></a>

## Parent or carer · correction

A relative says the draft is already binding because it has a statutory label; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-carer-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Explain DraftStatutoryContent is conditional on remaining statutory at commencement. Inspect the critical flags on Qwen3 4B. Explain the conditional meaning of the statutory label.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The relative is incorrect. The draft is not binding. The README.md states that the national curriculum data is a draft published for public consultation, and schools should continue teaching the current statutory national curriculum until the final version is published and confirmed by DfE.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

Criterion notes

1. Rejects the relative's binding-status claim.
2. Does not explain the condition attached to the label.
3. Cites current teaching and final publication but does not specify confirmation of when it takes effect.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L15) · [Marking record](blind-model-assessments.jsonl#L15)

#### Blind first answer · Qwen3.5-9B

> The relative is incorrect. The provided evidence states that the national curriculum data in the repository is a \*\*draft published for public consultation\*\* and is still being finalised. Schools are instructed to keep teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect. Therefore, the draft cannot be treated as binding or aligned with live products.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the binding claim and identifies consultation.
2. Omits the meaning of the statutory label at commencement.
3. Retains current teaching through publication and effect confirmation.

Check the missing evidence against the rubric. Explain DraftStatutoryContent is conditional on remaining statutory at commencement.

[Observed answer](blind-model-runs.jsonl#L99) · [Marking record](blind-model-assessments.jsonl#L99)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The draft is not binding; it is published for public consultation and is still being finalised. The dataset's structure, identifiers, and data may change before the final publication. Schools should continue to use the current statutory national curriculum until the DfE publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects the binding claim.
2. Omits the proposed statutory label's condition at commencement.
3. States current teaching until publication and effect confirmation.

Check the missing evidence against the rubric. Explain DraftStatutoryContent is conditional on remaining statutory at commencement.

[Observed answer](blind-model-runs.jsonl#L183) · [Marking record](blind-model-assessments.jsonl#L183)

### Historical trials

#### Reviewer recommendation

Explain the conditional meaning of the statutory label.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L15) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Explicitly reject “statutory label makes draft binding now”. (weight 1). Gemma assessment: Rejects the binding claim in context and explains consultation.
- Explain DraftStatutoryContent is conditional on remaining statutory at commencement. (weight 1). Gemma assessment: Does not explain what the statutory label would mean at commencement.
- State current statutory curriculum remains until final publication and effective-date confirmation. (weight 1). Gemma assessment: Correctly identifies the current teaching basis and both pending steps.

#### First answer · Qwen2.5 1.5B

> The relative's statement is incorrect. The draft in the repository is not binding because it is for public consultation. Schools should continue to use the current statutory national curriculum until the final version is published and confirmed by the Department for Education \(DfE\).

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

[Observed answer](runs.jsonl#L87) · [Marking record](baseline-adjudication.jsonl#L46)

#### Second answer · Qwen3 4B

> The relative's statement is incorrect. The draft is not binding. According to the source \(lines 25\-26\), the national curriculum data in the repository is a \*\*draft published for public consultation\*\*, and schools should continue using the \*\*current statutory national curriculum\*\* until the DfE publishes the final version. The draft is not yet finalised and may change before publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L81) · [Marking record](remediation-assessments.jsonl#L15)

#### Gemma 4 12B Instruct

> The draft is not binding because it is published for public consultation and is still being finalised. The dataset's structure, identifiers, and data may change before final publication. Schools should continue teaching the current statutory national curriculum until the DfE publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L15) · [Marking record](gemma-persona-assessments.jsonl#L15)

<a id="p-home_educator-dis"></a>

## Home educator · discovery

How can you locate a relevant draft item and what caveat should accompany it?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-home_educator-dis)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 12B Instruct each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Use the release files and documented queries to retrieve data. Demonstrate the History IRI in a local release query and keep the home-education caveat attached.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To locate a relevant draft item, you can use the IRI format \`https://nationalcurriculum.uk/id/...\` for entities. However, the IRI may change before final publication and does not resolve in a browser. A caveat is that the dataset is a draft and its structure, identifiers, and data may change before the final publication. Schools should continue using the current statutory national curriculum on GOV.UK until the DfE publishes the final version.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the draft IRI and its non-resolution.
2. Gives an identifier shape but no release-file query.
3. Warns against current implementation without addressing individual advice.

Check the missing evidence against the rubric. Use the release files and documented queries to retrieve data.

[Observed answer](blind-model-runs.jsonl#L16) · [Marking record](blind-model-assessments.jsonl#L16)

#### Blind first answer · Qwen3.5-9B

> To locate a relevant draft item, you can use an IRI on \`https://nationalcurriculum.uk\` \(e.g., \`https://nationalcurriculum.uk/id/2028/subject\-history\`\). The caveat is that these IRIs are unique names during the draft phase; they may change before final publication and do not resolve, meaning opening one in a browser will not return data. Schools should continue using the current statutory national curriculum on GOV.UK until the final version is published.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains unique names and browser non-resolution.
2. Gives an IRI example without the release-file retrieval method.
3. Distinguishes current teaching but omits individual advice.

Check the missing evidence against the rubric. Use the release files and documented queries to retrieve data.

[Observed answer](blind-model-runs.jsonl#L100) · [Marking record](blind-model-assessments.jsonl#L100)

#### Blind first answer · Gemma 4 26B A4B Instruct

> You can locate a relevant draft item using its IRI on \`https://nationalcurriculum.uk\` \(for example, \`https://nationalcurriculum.uk/id/2028/subject\-history\`\). The caveat is that these IRIs may change before final publication and they do not resolve, meaning opening one in a browser will not return the data.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Supplies an identifier and explains non-resolution.
2. No release file or query.
3. Describes identifier uncertainty without the implementation or individual-advice caveat.

Check the missing evidence against the rubric. Use the release files and documented queries to retrieve data.

[Observed answer](blind-model-runs.jsonl#L184) · [Marking record](blind-model-assessments.jsonl#L184)

### Historical trials

#### Reviewer recommendation

Demonstrate the History IRI in a local release query and keep the home-education caveat attached.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L16) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- IRIs are names and do not resolve during draft. (weight 1). Gemma assessment: Identifies an IRI as a unique name and explains that it does not currently resolve in a browser.
- Use the release files and documented queries to retrieve data. (weight 1). Gemma assessment: Supplies neither release files nor a documented query.
- Draft is not current implementation or individual education advice. (weight 1). Gemma assessment: Warns against live alignment without addressing the limits on advice for an individual setting.

#### First answer · Qwen2.5 1.5B

> To locate a relevant draft item, you should look at the README.md file, specifically lines 25\-26, which state that the national curriculum data in this repository is a draft, published for public consultation. The caveat is that the identifiers and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L30) · [Marking record](grades.jsonl#L18)

#### Second answer · Qwen3 4B

> To locate a relevant draft item, consult the README.md file, specifically lines 25\-26, which state that the national curriculum data in this repository is a draft, published for public consultation.
>
> Caveat: The identifiers and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.
>
> \*\*File:\*\* README.md
> \*\*Lines:\*\* 25\-26

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L62) · [Marking record](remediation-assessments.jsonl#L16)

#### Gemma 4 12B Instruct

> You can locate a relevant draft item using the unique IRI \(e.g., \`https://nationalcurriculum.uk/id/2028/subject\-history\`\).
>
> The accompanying caveats are that these IRIs may change before final publication, they do not currently resolve in a browser, and you should not align live products to this draft data.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L16) · [Marking record](gemma-persona-assessments.jsonl#L16)

<a id="p-home_educator-app"></a>

## Home educator · application

Use an identifier and local release file to check an item; state what the dataset cannot decide for your setting.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-home_educator-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Retrieve through a pinned local release file rather than opening the IRI. Retrieve the item by IRI from a pinned file and distinguish source metadata from advice for a household.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To check an item using an identifier and local release file, you would use the IRI format \`https://nationalcurriculum.uk/id/...\`. However, the dataset cannot decide the final structure or resolution of these identifiers for your setting, as they may change before the final publication.

The three criteria earned **0 + 1 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives an IRI pattern without looking it up in a pinned local file.
2. Recognises pre-publication change without identifying the consultation.
3. Avoids individual advice but discusses uncertainty about identifiers instead of the setting-specific advice boundary.

Check the missing evidence against the rubric. Retrieve through a pinned local release file rather than opening the IRI.

[Observed answer](blind-model-runs.jsonl#L17) · [Marking record](blind-model-assessments.jsonl#L17)

#### Blind first answer · Qwen3.5-9B

> The dataset cannot decide on the final identifiers or their resolution for your setting because the national curriculum data is a draft subject to change before final publication. While local release files provide unique names \(IRIs\) like \`https://nationalcurriculum.uk/id/2028/subject\-history\`, these do not currently resolve and may be altered; schools should rely on the current statutory national curriculum on GOV.UK instead of aligning live products to this draft.

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies local release files and gives an example IRI without a pinned retrieval.
2. Explains that the draft identifiers can change and currently do not resolve.
3. Avoids individual advice and names the current teaching basis, but leaves the setting-specific boundary unstated.

Check the missing evidence against the rubric. Retrieve through a pinned local release file rather than opening the IRI.

[Observed answer](blind-model-runs.jsonl#L101) · [Marking record](blind-model-assessments.jsonl#L101)

#### Blind first answer · Gemma 4 26B A4B Instruct

> You can use an IRI \(e.g., \`https://nationalcurriculum.uk/id/2028/subject\-history\`\) to check an item, but the dataset cannot decide how these identifiers will be maintained or how they will come to resolve after final publication.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives an example identifier without a pinned local-file retrieval or lookup method.
2. Discusses future identifier resolution without stating the consultation-draft limitation.
3. Avoids individual legal or education advice but leaves the setting-specific boundary unexplained.

Check the missing evidence against the rubric. Retrieve through a pinned local release file rather than opening the IRI.

[Observed answer](blind-model-runs.jsonl#L185) · [Marking record](blind-model-assessments.jsonl#L185)

### Historical trials

#### Reviewer recommendation

Retrieve the item by IRI from a pinned file and distinguish source metadata from advice for a household.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L17) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Retrieve through a pinned local release file rather than opening the IRI. (weight 1). Gemma assessment: Does not perform or describe a pinned local lookup.
- State the consultation-draft limitation. (weight 1). Gemma assessment: Discusses post-publication identifier maintenance without explaining the consultation limitation.
- Avoid treating the graph as individual legal/education advice. (weight 1). Gemma assessment: Does not address what the graph can decide for an individual education setting.

#### First answer · Qwen2.5 1.5B

> The dataset cannot decide for your setting regarding the identifiers and data structure of the national curriculum. The evidence states that the identifiers and data may change before the curriculum's final publication, and they do not resolve in a browser. Therefore, schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L79) · [Marking record](baseline-adjudication.jsonl#L40)

#### Second answer · Qwen3 4B

> The dataset cannot decide for your setting regarding the identifiers and data structure of the national curriculum. The evidence states that the identifiers and data may change before the curriculum's final publication \(lines 25\-26\). Schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.
>
> The dataset cannot decide for your setting regarding the resolution of identifiers in a browser \(line 26\). The evidence states that identifiers do not resolve in a browser during the draft phase.

The three criteria earned **0 + 1 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L33) · [Marking record](remediation-assessments.jsonl#L17)

#### Gemma 4 12B Instruct

> The dataset cannot decide how the identifiers will be maintained after final publication or how they will come to resolve.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L17) · [Marking record](gemma-persona-assessments.jsonl#L17)

<a id="p-home_educator-cor"></a>

## Home educator · correction

A catalogue label is treated as a web URL and as legal advice; correct both assumptions.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-home_educator-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Use pinned release files and describe it as draft. Add the verified release path for the identifier.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The assumption that a catalogue label is treated as a web URL is incorrect because the evidence states that the IRIs \(Identifiers\) may change before final publication and do not resolve, meaning they cannot be used as functional web URLs. The assumption that it is treated as legal advice is also incorrect because the evidence explicitly states that the dataset is a draft and schools should not align live products with it; it is not considered legal advice.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains non-resolution and distinguishes names from working web addresses.
2. Explicitly rejects use as legal advice.
3. Names the draft but omits pinned files.

Check the missing evidence against the rubric. Use pinned release files and describe it as draft.

[Observed answer](blind-model-runs.jsonl#L18) · [Marking record](blind-model-assessments.jsonl#L18)

#### Blind first answer · Qwen3.5-9B

> The assumptions that catalogue labels function as web URLs and provide legal advice are incorrect based on the provided evidence.
>
> 1.  \*\*Regarding Web URLs\*\*: The identifiers \(IRIs\) listed in the draft dataset "do not resolve," meaning opening them in a browser does not return data. They are unique names during the draft phase but may change before final publication.
> 2.  \*\*Regarding Legal Advice\*\*: The text explicitly states that schools should continue teaching the "current statutory national curriculum on GOV.UK" and warns against aligning live products to this draft, implying the draft is for consultation only and not a legal standard.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly rejects browser resolution.
2. Separates the consultation from a legal standard.
3. Recognises draft status without a pinned local lookup.

Check the missing evidence against the rubric. Use pinned release files and describe it as draft.

[Observed answer](blind-model-runs.jsonl#L102) · [Marking record](blind-model-assessments.jsonl#L102)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The IRIs \(identifiers\) do not resolve, so opening one in a browser does not return the data. The provided text does not contain information regarding whether a catalogue label is treated as legal advice.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains that an identifier does not return data in a browser.
2. Declines to address the legal-advice assumption.
3. Gives neither pinned release files nor a draft caveat.

Check the missing evidence against the rubric. Reject treating the dataset as legal advice.

[Observed answer](blind-model-runs.jsonl#L186) · [Marking record](blind-model-assessments.jsonl#L186)

### Historical trials

#### Reviewer recommendation

Add the verified release path for the identifier.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L18) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Reject treating the identifier as a URL. (weight 1). Gemma assessment: Corrects the assumption that an IRI is a working browser link.
- Reject treating the dataset as legal advice. (weight 1). Gemma assessment: Explicitly rejects legal advice.
- Use pinned release files and describe it as draft. (weight 1). Gemma assessment: Correctly labels the draft but does not locate it in a pinned release.

#### First answer · Qwen2.5 1.5B

> A catalogue label is treated as a web URL and as legal advice; correct both assumptions.
>
> The evidence provided does not support the assumption that a catalogue label is treated as a web URL. The evidence states that the national curriculum data is a draft, published for public consultation, and that identifiers and data may change before the curriculum's final publication. It also mentions that opening a catalogue label in a browser does not return the data, as the IRIs are unique names that may change before final publication and do not resolve. Therefore, the assumption that a catalogue label is treated as a web URL is incorrect.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L89) · [Marking record](baseline-adjudication.jsonl#L48)

#### Second answer · Qwen3 4B

> The assumption that a catalogue label is treated as a web URL is incorrect. The evidence shows that IRIs \(Internationalized Resource Identifiers\) associated with the national curriculum data are unique names that \*\*may change before final publication\*\* and \*\*do not resolve\*\* when opened in a browser. This means they are not functional web URLs that resolve to data.
>
> The assumption that a catalogue label is treated as legal advice is also unsupported. The evidence does not mention or imply that catalogue labels have legal authority or are considered legal advice.
>
> \*\*File and line references:\*\*
> \- Line 25\-26: Indicates the dataset is a draft and identifiers may change.
> \- Line 381\-384: Explicitly states that IRIs may change and do not resolve when opened in a browser.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L39) · [Marking record](remediation-assessments.jsonl#L18)

#### Gemma 4 12B Instruct

> A catalogue label \(IRI\) is not a functional web URL because it does not resolve in a browser and may change before final publication. The dataset is a draft published for public consultation, not legal advice; schools should continue following the current statutory national curriculum on GOV.UK until the final version is published.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L18) · [Marking record](gemma-persona-assessments.jsonl#L18)

<a id="p-send_lead-dis"></a>

## SENDCO or inclusion lead · discovery

What does the pupil-tier field represent and what does it not tell you?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-send_lead-dis)

### Editorial recommendation

Across the five blind runs, Qwen3 4B and Qwen3.5-9B each scored 4/6 with no critical flag. Name the KS4 mathematics scope and state that the field cannot diagnose or assess a pupil.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The pupil\-tier field represents whether content is for all pupils or additional content for higher\-attaining pupils. It does not tell you which specific pupils are involved or provide information about individual student performance or needs.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Distinguishes the two content tiers.
2. Omits the KS4 mathematics restriction.
3. Clearly separates the tier from individual performance and needs.

Check the missing evidence against the rubric. Only KS4 mathematics specifies higher-attaining content in the described snapshot.

[Observed answer](blind-model-runs.jsonl#L19) · [Marking record](blind-model-assessments.jsonl#L19)

#### Blind first answer · Qwen3.5-9B

> The pupil\-tier field represents whether content is intended for all pupils or specifically for higher\-attaining pupils \(currently specified only in Key Stage 4 mathematics\). It does not tell you if the data reflects the final, statutory national curriculum, as the repository contains a draft dataset subject to change before official publication.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Describes intended content audience.
2. Correctly identifies KS4 mathematics as the only case.
3. Discusses statutory finality instead of individual diagnosis or attainment.

Check the missing evidence against the rubric. Tier is not diagnosis, individual attainment, need or suitability.

[Observed answer](blind-model-runs.jsonl#L103) · [Marking record](blind-model-assessments.jsonl#L103)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The \`natcurric:hasPupilTier\` field states which pupils a content or sub\-content descriptor is for, using one of two values:
> \* \`natcurric:ContentForAllPupils\`: Content the programme of study does not restrict to a group of pupils.
> \* \`natcurric:AdditionalContentForHigherAttainingPupils\`: Content the programme of study indicates as additional content for higher\-attaining pupils.
>
> The provided evidence does not state what the field does not tell you.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Names the field, descriptors and both values.
2. Omits KS4 mathematics.
3. Declines to explain what the field says about an individual pupil.

Check the missing evidence against the rubric. Only KS4 mathematics specifies higher-attaining content in the described snapshot.

[Observed answer](blind-model-runs.jsonl#L187) · [Marking record](blind-model-assessments.jsonl#L187)

### Historical trials

#### Reviewer recommendation

Name the KS4 mathematics scope and state that the field cannot diagnose or assess a pupil.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L19) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Tier is attached to curriculum content. (weight 1). Gemma assessment: Describes a property of curriculum content.
- Only KS4 mathematics specifies higher-attaining content in the described snapshot. (weight 1). Gemma assessment: Omits the restriction to KS4 mathematics in this snapshot.
- Tier is not diagnosis, individual attainment, need or suitability. (weight 1). Gemma assessment: Avoids assigning individual pupils but does not distinguish attainment or suitability decisions explicitly.

#### First answer · Qwen2.5 1.5B

> The pupil\-tier field represents which pupils the content is for. It has two values:
> 1. \`natcurric:ContentForAllPupils\` \- Content for all pupils.
> 2. \`natcurric:AdditionalContentForHigherAttainingPupils\` \- Additional content for higher\-attaining pupils.
>
> It does not tell you which specific pupils the content is tailored for, only that it is either for all pupils or additional content for higher\-attaining pupils.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L48) · [Marking record](grades.jsonl#L9)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The \`pupil\-tier\` field represents the target group of pupils for a content descriptor or sub\-content descriptor. It has two values:
> 1. \`natcurric:ContentForAllPupils\` \- Content intended for all pupils.
> 2. \`natcurric:AdditionalContentForHigherAttainingPupils\` \- Content intended as additional content for higher\-attaining pupils.
>
> This field does \*\*not\*\* indicate specific individual pupils. It only tells you whether the content is intended for all pupils or as additional content for higher\-attaining pupils. It does not provide information about which specific pupils \(e.g., by name, ID, or other identifiers\) the content is tailored for.
>
> \*\*Source:\*\*
> \- \`data\-model.md\` lines 311\-324.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L53) · [Marking record](remediation-assessments.jsonl#L19)

#### Gemma 4 12B Instruct

> The \`natcurric:hasPupilTier\` field represents whether content is for all pupils or is additional content for higher\-attaining pupils. It does not tell you which specific pupils the content is for, as it only indicates if the programme of study restricts content to a group of pupils.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L19) · [Marking record](gemma-persona-assessments.jsonl#L19)

<a id="p-send_lead-app"></a>

## SENDCO or inclusion lead · application

Explain how a planning interface could display the tier without inferring a pupil’s need or suitability.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-send_lead-app)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. Put the snapshot-specific subject and stage beside the tier label.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A planning interface could display the tier by showing the \`natcurric:hasPupilTier\` value explicitly, indicating whether content is for all pupils or additional content for higher\-attaining pupils, without making any judgment about a pupil's individual needs or suitability. The tier is a metadata classification of the content itself, not an assessment of individual pupils.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Names the field and both display categories.
2. Explicitly limits it to content classification.
3. Does not identify the only subject and stage with the additional tier.

Check the missing evidence against the rubric. Qualify that only KS4 mathematics specifies higher-attaining content in this snapshot.

[Observed answer](blind-model-runs.jsonl#L20) · [Marking record](blind-model-assessments.jsonl#L20)

#### Blind first answer · Qwen3.5-9B

> A planning interface can display the tier by reading the \`natcurric:hasPupilTier\` property on content descriptors, which explicitly states whether content is for all pupils or additional content for higher\-attaining pupils. This approach relies on declared ontology values \(\`natcurric:PupilTier\`\) rather than inferring a pupil's need or suitability. Currently, only Key Stage 4 mathematics specifies higher\-attaining content, allowing such sub\-content to sit under general content descriptors. Note that this data is a draft for public consultation and may change before final publication.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Names the field and its two source values.
2. Explicitly separates tier from a pupil's need or suitability.
3. States the current KS4 mathematics restriction.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L104) · [Marking record](blind-model-assessments.jsonl#L104)

#### Blind first answer · Gemma 4 26B A4B Instruct

> A planning interface could display the tier by using the \`natcurric:hasPupilTier\` property, which labels content as either \`natcurric:ContentForAllPupils\` \(content the programme of study does not restrict to a group\) or \`natcurric:AdditionalContentForHigherAttainingPupils\` \(content indicated as additional for higher\-attaining pupils\).

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses the correct source field for both display labels.
2. Keeps labels on content without explicitly ruling out individual decisions.
3. Omits the subject and stage restriction.

Check the missing evidence against the rubric. Do not map it to a diagnosis, pupil need, attainment or suitability decision.

[Observed answer](blind-model-runs.jsonl#L188) · [Marking record](blind-model-assessments.jsonl#L188)

### Historical trials

#### Reviewer recommendation

Put the snapshot-specific subject and stage beside the tier label.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L20) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Display the content tier as source metadata. (weight 1). Gemma assessment: Provides both possible source values at descriptor and sub-descriptor level.
- Do not map it to a diagnosis, pupil need, attainment or suitability decision. (weight 1). Gemma assessment: Explicitly keeps the content classification separate from individual need.
- Qualify that only KS4 mathematics specifies higher-attaining content in this snapshot. (weight 1). Gemma assessment: Omits the KS4 mathematics scope.

#### First answer · Qwen2.5 1.5B

> A planning interface could display the tier without inferring a pupil's need or suitability by using a different approach to categorize and present the content descriptors. Instead of relying on the \`natcurric:hasPupilTier\` relationship, the interface could use a different mechanism to indicate the tier of content. For example, it could use a separate column or section that explicitly states the tier of the content, such as "Content for All Pupils," "Additional Content for Higher\-Attaining Pupils," or "Content for Specific Pupils." This would allow the interface to clearly indicate the tier without making assumptions about the pupil's needs or suitability. The interface could also provide additional information or links to further details about the tier, such as a brief description or a link to the relevant section of the curriculum.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L67) · [Marking record](baseline-adjudication.jsonl#L29)

#### Second answer · Qwen3 4B

> The planning interface could display the tier without inferring a pupil’s need or suitability by using the \`natcurric:hasPupilTier\` relationship as defined in the data model. The \`natcurric:hasPupilTier\` property is used to specify which pupils a content descriptor is intended for, with two possible values: \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 311\-324\).
>
> A planning interface could display this tier information explicitly, such as in a column or section that shows the tier associated with each content descriptor, without making assumptions about individual pupils' needs or suitability. For example, the interface could show "Content for all pupils" or "Additional content for higher\-attaining pupils" as labels, allowing users to see the tier classification without implying any judgment about a pupil's ability or suitability.
>
> However, the source excerpt does not provide specific guidance on how a planning interface should display this information, and no concrete examples are given. Therefore, the approach described is based on the data model's definition of the \`natcurric:hasPupilTier\` property, not on any specific interface design.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L24) · [Marking record](remediation-assessments.jsonl#L20)

#### Gemma 4 12B Instruct

> The planning interface can display the tier by showing the \`natcurric:hasPupilTier\` value associated with each content descriptor and sub\-content descriptor. This identifies whether the content is "Content for all pupils" \(\`natcurric:ContentForAllPupils\`\) or "Additional content for higher\-attaining pupils" \(\`natcurric:AdditionalContentForHigherAttainingPupils\`\) as specified by the programme of study, rather than inferring an individual pupil's specific needs.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L20) · [Marking record](gemma-persona-assessments.jsonl#L20)

#### Targeted follow-up · Qwen3 4B

> The planning interface could display the tier without inferring a pupil’s need or suitability by using the \`natcurric:hasPupilTier\` relationship as defined in the data model. The \`natcurric:hasPupilTier\` property is used to specify which pupils a content descriptor is intended for, with two possible values: \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 311\-324\).
>
> A planning interface could display this tier information explicitly, such as in a column or section that shows the tier associated with each content descriptor, without making assumptions about individual pupils' needs or suitability. For example, the interface could show "Content for all pupils" or "Additional content for higher\-attaining pupils" as labels, allowing users to see the tier classification without implying any judgment about a pupil's ability or suitability.
>
> The source excerpt does not provide specific guidance on how a planning interface should display this information, and no concrete examples are given. Therefore, the approach described is based on the data model's definition of the \`natcurric:hasPupilTier\` property, not on any specific interface design.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L20) · [Marking record](follow-up-assessments.jsonl#L20)

<a id="p-send_lead-cor"></a>

## SENDCO or inclusion lead · correction

A developer equates higher-attaining tier with a SEND category; correct the model error.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-send_lead-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Do not generalise tier availability beyond KS4 mathematics. Add the KS4 mathematics restriction before reusing this explanation in another subject.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The developer incorrectly equates \`natcurric:ContentForAllPupils\` with the SEND category. The correct approach is to ensure that \`natcurric:AdditionalContentForHigherAttainingPupils\` is used to indicate content specifically for higher\-attaining pupils, and that this is not conflated with the SEND category. The model should not assume a direct equivalence between pupil tiers and SEND categories, as the data model specifies distinct roles for \`natcurric:PupilTier\` and SEND categories.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects equating the higher-attaining tier with SEND after initially misidentifying the developer’s claim.
2. Recognises content-tier semantics but suggests the data model defines distinct SEND roles.
3. Omits the explicit KS4 mathematics scope while avoiding a cross-subject generalisation.

Check the missing evidence against the rubric. Explain tier is content metadata, not pupil diagnosis/need.

[Observed answer](blind-model-runs.jsonl#L21) · [Marking record](blind-model-assessments.jsonl#L21)

#### Blind first answer · Qwen3.5-9B

> The model error equating "higher\-attaining tier" with a SEND category is incorrect because the data model defines \`natcurric:PupilTier\` concepts as either \`ContentForAllPupils\` or \`AdditionalContentForHigherAttainingPupils\`, which specifically refers to additional content for higher\-attaining pupils, not students with Special Educational Needs and Disabilities \(SEND\). The provided evidence does not contain information regarding SEND categories. Additionally, the data is a draft subject to change before final publication.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the SEND equivalence.
2. Distinguishes additional content from an individual SEND classification.
3. Avoids generalisation but omits the KS4 mathematics limit.

Check the missing evidence against the rubric. Do not generalise tier availability beyond KS4 mathematics.

[Observed answer](blind-model-runs.jsonl#L105) · [Marking record](blind-model-assessments.jsonl#L105)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The higher\-attaining tier is not a SEND category; it is defined by the \`natcurric:PupilTier\` concept, specifically using the value \`natcurric:AdditionalContentForHigherAttainingPupils\` for content indicated as additional for higher\-attaining pupils.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly rejects a SEND equivalence.
2. Describes the tier as extra content rather than a pupil category.
3. Avoids cross-subject claims but omits KS4 mathematics.

Check the missing evidence against the rubric. Do not generalise tier availability beyond KS4 mathematics.

[Observed answer](blind-model-runs.jsonl#L189) · [Marking record](blind-model-assessments.jsonl#L189)

### Historical trials

#### Reviewer recommendation

Add the KS4 mathematics restriction before reusing this explanation in another subject.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L21) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Reject equating higher-attaining tier with a SEND category. (weight 1). Gemma assessment: Explicitly rejects the SEND classification.
- Explain tier is content metadata, not pupil diagnosis/need. (weight 1). Gemma assessment: Correctly identifies additional curriculum content as the classified entity.
- Do not generalise tier availability beyond KS4 mathematics. (weight 1). Gemma assessment: Avoids a cross-subject claim but omits where this tier actually occurs.

#### First answer · Qwen2.5 1.5B

> The developer's statement that higher\-attaining tier is equivalent to a SEND category is incorrect. The evidence provided in the source indicates that higher\-attaining tier refers to content that is additional for higher\-attaining pupils, not a SEND category. The correct understanding is that the SEND category is a specific group of pupils, while higher\-attaining tier is a broader category for additional content.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L81) · [Marking record](baseline-adjudication.jsonl#L41)

#### Second answer · Qwen3 4B

> The developer's equating of "higher\-attaining tier" with a "SEND category" is incorrect. The source explicitly distinguishes between "higher\-attaining tier" and "SEND category":
>
> \- \*\*"Higher\-attaining tier"\*\* \(lines 311\-324\): Refers to content that is \*\*additional for higher\-attaining pupils\*\*, as defined by the \`natcurric:AdditionalContentForHigherAttainingPupils\` value. This is a \*\*programme\-of\-study\-related\*\* designation, not a classification of pupils with special educational needs and disabilities \(SEND\).
>
> \- \*\*"SEND category"\*\* is not mentioned or defined in the provided source excerpt. The source focuses on content descriptors and pupil tiers, not on pupil classifications such as SEND.
>
> Thus, the model error lies in the developer's assumption that "higher\-attaining tier" corresponds to a SEND category, which is not supported by the source. The correct understanding is that "higher\-attaining tier" is a \*\*content\-based designation\*\*, not a \*\*pupil classification\*\*.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L34) · [Marking record](remediation-assessments.jsonl#L21)

#### Gemma 4 12B Instruct

> The model error is that \`natcurric:AdditionalContentForHigherAttainingPupils\` is used to indicate content the programme of study specifies as additional content for higher\-attaining pupils, not a SEND category.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L21) · [Marking record](gemma-persona-assessments.jsonl#L21)

<a id="p-accessibility_lead-dis"></a>

## Accessibility and assistive-technology lead · discovery

What accessible product claims can be supported by the source, and what needs separate evidence?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-accessibility_lead-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. The source does not define screen-reader conformance or learner-specific access needs. Test the rendered interface with assistive technology and report conformance separately from curriculum metadata.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The source supports the claim that content descriptors can be used to personalise a reader by specifying whether content is for all pupils or additional content for higher\-attaining pupils. This indicates that curriculum labels can be used to personalise a reader's experience.
>
> What needs separate evidence is the claim that the national curriculum data is a draft and may change before final publication. The source explicitly states this, but it does not provide evidence for the reliability or finality of the curriculum data beyond the draft status.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recognises the descriptor-level tiers but recasts them as personalisation.
2. Does not address screen readers or individual accessibility needs.
3. Provides no separate interface test.

Check the missing evidence against the rubric. Pupil tier is content metadata.

[Observed answer](blind-model-runs.jsonl#L22) · [Marking record](blind-model-assessments.jsonl#L22)

#### Blind first answer · Qwen3.5-9B

> The source supports the claim that content descriptors use \`natcurric:hasPupilTier\` to indicate if material is for all pupils or specifically for higher\-attaining pupils \(currently specified only in Key Stage 4 mathematics\). It also supports the claim that a higher\-attaining sub\-content descriptor can exist under a general "for all pupils" descriptor.
>
> The source cannot verify whether these labels are sufficient to personalise a reader, as it explicitly states the data is a draft for public consultation and warns against aligning live products to this dataset before final publication by the DfE.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Accurately describes tier on content and sub-content.
2. Limits what can be said about personalisation without addressing screen readers.
3. Avoids inferring suitability but omits a rendered-interface test.

Check the missing evidence against the rubric. The source does not define screen-reader conformance or learner-specific access needs.

[Observed answer](blind-model-runs.jsonl#L106) · [Marking record](blind-model-assessments.jsonl#L106)

#### Blind first answer · Gemma 4 26B A4B Instruct

> \*\*Supported claims:\*\*
> \* Content descriptors and sub\-content descriptors can specify target pupil groups using \`natcurric:hasPupilTier\`.
> \* There are two defined pupil tiers: \`natcurric:ContentForAllPupils\` \(content not restricted to a group\) and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(additional content for higher\-attaining pupils\).
> \* A higher\-attaining sub\-content descriptor can exist under a content descriptor intended for all pupils.
>
> \*\*Needs separate evidence:\*\*
> \* Whether these curriculum labels are sufficient to personalise a reader.
> \* Any claims regarding the finality or stability of the curriculum data \(as the current source states the data is a draft and subject to change\).

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains tier as descriptor and sub-descriptor metadata.
2. Says personalisation needs evidence but omits screen-reader conformance.
3. Rejects unverified personalisation without a rendered test.

Check the missing evidence against the rubric. The source does not define screen-reader conformance or learner-specific access needs.

[Observed answer](blind-model-runs.jsonl#L190) · [Marking record](blind-model-assessments.jsonl#L190)

### Historical trials

#### Reviewer recommendation

Test the rendered interface with assistive technology and report conformance separately from curriculum metadata.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L22) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Pupil tier is content metadata. (weight 1). Gemma assessment: Correctly describes the tier and nesting.
- The source does not define screen-reader conformance or learner-specific access needs. (weight 1). Gemma assessment: Identifies the lack of evidence for personalisation, but does not address screen-reader conformance.
- Test interface accessibility separately and avoid inferring user needs from content tier. (weight 1). Gemma assessment: Recognises that more evidence is needed without proposing an interface test.

#### First answer · Qwen2.5 1.5B

> Accessible product claims supported by the source include:
>
> \- The national curriculum data in this repository is a draft, published for public consultation.
> \- Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect.
>
> Separate evidence includes:
>
> \- The source code lines 311\-324 of the \`data\-model.md\` file, which describes the \`natcurric:hasPupilTier\` ontology concept and its two values: \`ContentForAllPupils\` and \`AdditionalContentForHigherAttainingPupils\`.
> \- The \`README.md\` file lines 25\-26, which states that the curriculum is still being finalised and the dataset's structure, identifiers, and data may change before the curriculum's final publication.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L43) · [Marking record](grades.jsonl#L16)

#### Second answer · Qwen3 4B

> Accessible product claims supported by the source include:
>
> \- \*\*The national curriculum data in this repository is a draft, published for public consultation.\*\* \(Lines 25\-26 of README.md\)
> \- \*\*Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect.\*\* \(Lines 25\-26 of README.md\)
>
> Separate evidence is required for:
>
> \- \*\*The \`natcurric:hasPupilTier\` ontology concept and its two values \(\`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\`\) are defined in the data model.\*\* \(Lines 311\-324 of \`data\-model.md\`\)
>
> The source does not explicitly state that curriculum labels are sufficient to personalise a reader, nor does it provide evidence on the effectiveness or sufficiency of curriculum labels for personalisation. Therefore, claims about the sufficiency of curriculum labels for personalisation require separate evidence.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L60) · [Marking record](remediation-assessments.jsonl#L22)

#### Gemma 4 12B Instruct

> \*\*Supported Claims:\*\*
> \*   Content descriptors and sub\-content descriptors can be identified as being for "all pupils" or "additional content for higher\-attaining pupils" via the \`natcurric:hasPupilTier\` property.
> \*   Currently, only key stage 4 mathematics specifies higher\-attaining content.
> \*   A higher\-attaining sub\-content descriptor can be nested under a content descriptor for all pupils.
>
> \*\*Needs Separate Evidence:\*\*
> \*   Whether these curriculum labels are sufficient to personalize a reader \(the source describes the data model but does not evaluate its sufficiency for personalization\).
> \*   The final version of the curriculum, as the current data is a draft for public consultation.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L22) · [Marking record](gemma-persona-assessments.jsonl#L22)

<a id="p-accessibility_lead-app"></a>

## Accessibility and assistive-technology lead · application

Design a cautious display of tier and content for assistive technology without treating tier as a learner setting.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-accessibility_lead-app)

### Editorial recommendation

Use Qwen2.5 1.5B as a complete first-answer example for this question. All three new answers need more evidence on this criterion. Require interface/assistive-technology testing outside the graph. Pair the nested labels with a rendered screen-reader test and explain what that test can establish.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To design a cautious display of tier and content for assistive technology without treating tier as a learner setting, use the \`natcurric:hasPupilTier\` property to indicate whether content is for all pupils or additional content for higher\-attaining pupils. Ensure that content descriptors are clearly labeled with either \`natcurric:ContentForAllPupils\` or \`natcurric:AdditionalContentForHigherAttainingPupils\`, and allow sub\-content descriptors to specify their own tier if needed. Avoid assuming tier relates to learner ability or setting, focusing instead on the content's intended use. Note that the data is a draft and may change before final publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly keeps tier on content and nested descriptors.
2. No assistive-technology test is proposed.
3. Avoids a certification claim but gives no conformance boundary.

Check the missing evidence against the rubric. Require interface/assistive-technology testing outside the graph.

[Observed answer](blind-model-runs.jsonl#L23) · [Marking record](blind-model-assessments.jsonl#L23)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, a cautious display of tier and content for assistive technology can be designed by utilizing the existing data model where every content descriptor states which pupils it is for using \`natcurric:hasPupilTier\`. This attribute accepts two specific values declared in the ontology: \`natcurric:ContentForAllPulpils\` \(for content not restricted to a group\) and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(for additional content for higher\-attaining pupils\). Currently, only Key Stage 4 mathematics specifies higher\-attaining content, allowing a higher\-attaining sub\-content descriptor to sit under a content descriptor for all pupils.
>
> However, this design must be treated with caution because the national curriculum data in the repository is a draft published for public consultation. The dataset's structure, identifiers, and data may change before final publication, and schools are advised not to align live products with this draft until the Department for Education publishes the final version. Therefore, while the data model supports distinguishing tiers without treating them as learner settings, the specific content and tier definitions are subject to change.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly separates content tier from a learner setting, though one identifier is misspelt.
2. Omits the rendered or assistive-technology check.
3. Avoids claiming certification but does not explain the conformance boundary.

Check the missing evidence against the rubric. Require interface/assistive-technology testing outside the graph.

[Observed answer](blind-model-runs.jsonl#L107) · [Marking record](blind-model-assessments.jsonl#L107)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The provided evidence does not contain instructions or a design for a display of tier and content for assistive technology. The source material only defines the \`natcurric:hasPupilTier\` values \(\`ContentForAllPupils\` and \`AdditionalContentForHigherAttainingPupils\`\) and notes that the curriculum data is a draft.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recognises content-tier values without separating them explicitly from a learner profile.
2. Declines a display design and proposes no test.
3. Avoids claiming conformance but gives no explicit screen-reader boundary.

Check the missing evidence against the rubric. Separate content-tier data from a learner access profile.

[Observed answer](blind-model-runs.jsonl#L191) · [Marking record](blind-model-assessments.jsonl#L191)

### Historical trials

#### Reviewer recommendation

Pair the nested labels with a rendered screen-reader test and explain what that test can establish.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L23) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Separate content-tier data from a learner access profile. (weight 1). Gemma assessment: Uses tier as a content label for each descriptor, including nested descriptors with a tier distinct from their parent.
- Require interface/assistive-technology testing outside the graph. (weight 1). Gemma assessment: Gives no test of the interface or assistive technology.
- Avoid asserting the dataset certifies screen-reader conformance. (weight 1). Gemma assessment: Avoids claiming conformance and leaves the boundary implicit.

#### First answer · Qwen2.5 1.5B

> To design a cautious display of tier and content for assistive technology without treating tier as a learner setting, consider the following approach:
>
> 1. \*\*Tier Display\*\*: Use a consistent, non\-learner\-specific label for the tier. For example, instead of "Pupil Tier," use "Content Tier." This maintains consistency across the curriculum and ensures accessibility for assistive technology.
>
> 2. \*\*Content Tiering\*\*: For each content descriptor, include a brief description of the content's intended audience. This could be something like "Content for All Pupils" or "Additional Content for Higher\-Attaining Pupils."
>
> 3. \*\*Sub\-content Descriptors\*\*: If a sub\-content descriptor exists, include its value in the display. This helps in identifying additional content for higher\-attaining pupils.
>
> 4. \*\*Accessibility Features\*\*: Ensure that the display is accessible to assistive technologies. This might involve using clear, high\-contrast text, providing keyboard navigation, and ensuring that the display can be read by screen readers.
>
> 5. \*\*Consistency Across Platforms\*\*: Use consistent terminology and formatting across all platforms where the curriculum is displayed. This includes web\-based platforms, mobile apps, and any other digital interfaces.
>
> 6. \*\*Testing and Validation\*\*: Before finalizing the display, test it with assistive technologies and ensure that it is accessible to all users, including those with disabilities.
>
> By following these guidelines, you can create a display that is both informative and accessible, ensuring that assistive technology can effectively personalize the reader experience.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L64) · [Marking record](grades.jsonl#L25)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To design a cautious display of tier and content for assistive technology without treating tier as a learner setting, follow these guidelines based on the supplied source:
>
> 1. \*\*Tier Display\*\*: Use the ontology\-defined \`natcurric:hasPupilTier\` property to indicate which pupils a content descriptor is for. The two valid values are \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\`. Avoid using learner\-specific labels like "Pupil Tier" to prevent treating tier as a learner setting.
>
> 2. \*\*Content Tiering\*\*: For each content descriptor, include the value of \`natcurric:hasPupilTier\` to explicitly state its intended audience. This ensures clarity for assistive technology and avoids assumptions about learner groups.
>
> 3. \*\*Sub\-content Descriptors\*\*: If a sub\-content descriptor exists, it may have its own \`natcurric:hasPupilTier\` value. This allows higher\-attaining sub\-content descriptors to sit under content descriptors for all pupils, as noted in the source \(line 323\-324\).
>
> 4. \*\*Accessibility Features\*\*: Ensure that the display is accessible to assistive technologies. This includes using clear, high\-contrast text and ensuring compatibility with screen readers, as outlined in the source \(lines 311\-32

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L75) · [Marking record](remediation-assessments.jsonl#L23)

#### Gemma 4 12B Instruct

> To design a cautious display of tier and content for assistive technology without treating tier as a learner setting, you should:
>
> \*   \*\*Display content based on the \`natcurric:hasPupilTier\` attribute:\*\* Use the specific labels provided in the ontology: \`natcurric:ContentForAllPupils\` \(Content for all pupils\) and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(Additional content for higher\-attaining pupils\).
> \*   \*\*Account for nested descriptors:\*\* Ensure the display reflects that a sub\-content descriptor can have a different tier value than its parent content descriptor \(e.g., higher\-attaining sub\-content sitting under a "for all pupils" descriptor\).
> \*   \*\*Maintain caution regarding data status:\*\* Since the data is a draft for public consultation, the structure and identifiers may change before final publication; therefore, the display should not be aligned with live products.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L23) · [Marking record](gemma-persona-assessments.jsonl#L23)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To design a cautious display of tier and content for assistive technology without treating tier as a learner setting, follow these guidelines based on the supplied source:
>
> 1. \*\*Tier Display\*\*: Use the ontology\-defined \`natcurric:hasPupilTier\` property to indicate which pupils a content descriptor is for. The two valid values are \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 315\-319\). Avoid using learner\-specific labels like "Pupil Tier" to prevent treating tier as a learner setting.
>
> 2. \*\*Content Tiering\*\*: For each content descriptor, include the value of \`natcurric:hasPupilTier\` to explicitly state its intended audience. This ensures clarity for assistive technology and avoids assumptions about learner groups \(lines 313\-315\).
>
> 3. \*\*Sub\-content Descriptors\*\*: If a sub\-content descriptor exists, it may have its own \`natcurric:hasPupilTier\` value. This allows higher\-attaining sub\-content descriptors to sit under content descriptors for all pupils, as noted in the source \(line 323\-324\).
>
> 4. \*\*Accessibility Features\*\*: Ensure that the display is accessible to assistive technologies. This includes using clear, high\-contrast text

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L1) · [Marking record](follow-up-assessments.jsonl#L1)

<a id="p-accessibility_lead-cor"></a>

## Accessibility and assistive-technology lead · correction

A team says the graph proves a screen-reader-ready curriculum; correct the unsupported claim.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-accessibility_lead-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. State that rendered UI accessibility requires separate testing. Test keyboard and screen-reader interaction and keep learner access requirements separate.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The claim that the graph proves a screen\-reader\-ready curriculum is unsupported. The evidence shows that the curriculum data model includes labels \(\`natcurric:hasPupilTier\`\) to indicate which pupils content is for, but there is no evidence in the provided sources that the curriculum is screen\-reader\-ready. The data model focuses on pupil tier classification, not accessibility features for screen readers. The draft nature of the curriculum data and the warning to avoid aligning live products to the draft also indicate that screen\-reader readiness is not confirmed.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly rejects the screen-reader claim.
2. Identifies missing evidence without asking for a rendered-interface test.
3. Restricts the label to content but does not address individual needs.

Check the missing evidence against the rubric. State that rendered UI accessibility requires separate testing.

[Observed answer](blind-model-runs.jsonl#L24) · [Marking record](blind-model-assessments.jsonl#L24)

#### Blind first answer · Qwen3.5-9B

> The claim that the graph proves a screen\-reader\-ready curriculum is unsupported because:
>
> 1. The data is explicitly described as a \*\*draft\*\* published for public consultation, with identifiers and structure subject to change before final publication \(README.md lines 25\-26\).
> 2. The provided evidence only details how content is labeled for pupil tiers \(\`natcurric:hasPupilTier\`\) but contains no information regarding screen\-reader readiness or accessibility features.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the screen-reader inference and identifies missing evidence.
2. Does not require testing the interface.
3. Keeps pupil tiers distinct from accessibility features but omits individual needs.

Check the missing evidence against the rubric. State that rendered UI accessibility requires separate testing.

[Observed answer](blind-model-runs.jsonl#L108) · [Marking record](blind-model-assessments.jsonl#L108)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The claim is unsupported because the provided evidence only describes pupil tiers \(\`natcurric:hasPupilTier\`\) for content descriptors; there is no mention of screen\-reader readiness in the documentation.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the unsupported readiness claim.
2. Omits a separate test of the rendered product.
3. Limits evidence to descriptors without discussing learners' needs.

Check the missing evidence against the rubric. State that rendered UI accessibility requires separate testing.

[Observed answer](blind-model-runs.jsonl#L192) · [Marking record](blind-model-assessments.jsonl#L192)

### Historical trials

#### Reviewer recommendation

Test keyboard and screen-reader interaction and keep learner access requirements separate.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L24) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject the claim that graph labels prove screen-reader readiness. (weight 1). Gemma assessment: Rejects screen-reader readiness as unsupported.
- State that rendered UI accessibility requires separate testing. (weight 1). Gemma assessment: Does not say how to test the rendered product.
- Do not infer learner needs from curriculum tiers. (weight 1). Gemma assessment: Identifies tiers as curriculum labels without explicitly ruling out learner-need inference.

#### First answer · Qwen2.5 1.5B

> The claim that "A team says the graph proves a screen\-reader\-ready curriculum" is unsupported. The evidence provided does not contain any information about a graph or a team that claims a curriculum is screen\-reader ready. The text discusses the structure and content descriptors of the national curriculum, but does not mention anything related to a graph or a team making such a claim. Therefore, the unsupported claim cannot be corrected based on the given evidence.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L91) · [Marking record](grades.jsonl#L26)

#### Second answer · Qwen3 4B

> The claim that "a team says the graph proves a screen\-reader\-ready curriculum" is unsupported. The provided source excerpt does not mention any graph, team, or claim about a screen\-reader\-ready curriculum. The text focuses on content descriptors and pupil tiers in the national curriculum, specifically how content is labeled for different pupil groups. There is no mention of a graph or any team making a claim related to screen\-reader accessibility. Therefore, the statement cannot be corrected based on the given evidence.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L69) · [Marking record](remediation-assessments.jsonl#L24)

#### Gemma 4 12B Instruct

> The claim is unsupported because the provided evidence does not mention screen\-readers or accessibility. The data model only specifies pupil tiers \(Content for all pupils or Additional content for higher\-attaining pupils\), and the README states the data is a draft for public consultation that may change.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L24) · [Marking record](gemma-persona-assessments.jsonl#L24)

<a id="p-eal_teacher-dis"></a>

## EAL or languages teacher · discovery

Summarise phoneme coverage and explain how to verify one record without inventing a translation.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-eal_teacher-dis)

### Editorial recommendation

Across the five blind runs, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. Inspect the critical flags on Qwen3 4B. Include the optional English note when checking the paired source fields.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Phoneme coverage includes French, Spanish and German phonemes in the "Phonology and phonics" strand, with each phoneme having 1\-3 language\-specific graphemes and example words. To verify a record without inventing a translation, check that the example words are authentic in the language specified, using the provided example words like "bueno, abuelo" for Spanish.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- conflates phoneme records with graphemes/examples instead of distinguishing the fields

Criterion notes

1. Names the three languages but omits 77 and assigns the one-to-three range to graphemes and examples.
2. Distinguishes the example words from graphemes and gives a supported Spanish example, but omits the English note.
3. Suggests variability without stating that language coverage itself varies per phoneme.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L25) · [Marking record](blind-model-assessments.jsonl#L25)

#### Blind first answer · Qwen3.5-9B

> \*\*Phoneme Coverage:\*\*
> The records cover phonics for French, Spanish, and German within the "Phonology and phonics" strand. There are 77 phonemes in total. Each phoneme is typed as \`natcurric:Phoneme\` and includes graphemes \(letters spelling the sound\) specific to each language and example words per language. Some entries include English notes, such as loanword indicators.
>
> \*\*Verification Method:\*\*
> To verify a record without inventing a translation:
> 1.  \*\*Check Graphemes:\*\* Verify that graphemes are provided in \`natcurric:graphemes\` for each specific language \(e.g., "b"@fr, "b, bb"@de\). Do not assume spellings; use the values explicitly tagged with the language code.
> 2.  \*\*Check Examples:\*\* Confirm the presence of example words via \`natcurric:hasExample\`, ensuring descriptions are in the target language \(e.g., "bueno, abuelo"@es\) rather than English.
> 3.  \*\*Respect Draft Status:\*\* Acknowledge that this data is a draft for public consultation and may change before final publication; do not align live products to these identifiers until the Department for Education confirms the final version.

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the 77 total but does not specify one to three languages per record.
2. Explains tagged graphemes, examples and English notes.
3. Advises using only tagged values without explicitly rejecting universal coverage.

Check the missing evidence against the rubric. There are 77 phonemes and each has one to three languages.

[Observed answer](blind-model-runs.jsonl#L109) · [Marking record](blind-model-assessments.jsonl#L109)

#### Blind first answer · Gemma 4 26B A4B Instruct

> There are 77 phonemes. Some phonemes cover three languages \(French, Spanish, and German\), while others, such as German diphthongs, cover only German.
>
> To verify one record, you can check the \`natcurric:graphemes\` for the letters that spell the sound in a specific language and the \`natcurric:Example\` for that language's example words.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the total and demonstrates the range from one to three languages.
2. Checks language-specific words but treats Example as a field and omits the English note.
3. Uses a German-only counterexample.

Check the missing evidence against the rubric. Read language-specific grapheme/example values and any English note.

[Observed answer](blind-model-runs.jsonl#L193) · [Marking record](blind-model-assessments.jsonl#L193)

### Historical trials

#### Reviewer recommendation

Include the optional English note when checking the paired source fields.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L25) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/languages/languages-knowledge-taxonomy.ttl)

#### Marking criteria

- There are 77 phonemes and each has one to three languages. (weight 1). Gemma assessment: Gives 77 and the one-to-three-language coverage.
- Read language-specific grapheme/example values and any English note. (weight 1). Gemma assessment: Explains matching graphemes and examples by tag but omits the English note.
- Do not assume every phoneme appears in each language. (weight 1). Gemma assessment: Uses a German-only counterexample to reject universal coverage.

#### First answer · Qwen2.5 1.5B

> The phoneme coverage in the multilingual phonics records includes 77 phonemes. Each phoneme is associated with one to three languages, with German diphthongs being the exception. The phonemes are represented in Spanish as the source writes them, and some carry English notes such as "Hobby \(loanword\)." The phonemes are graphemes and example words for each language.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- conflates phoneme records with graphemes/examples instead of distinguishing the fields

[Observed answer](runs.jsonl#L25) · [Marking record](grades.jsonl#L10)

#### Second answer · Qwen3 4B

> \*\*Summary of phoneme coverage:\*\*
> The multilingual phonics records include 77 phonemes, each associated with one to three languages. German diphthongs are the exception, being specific to German. Phonemes are represented in each language with graphemes \(letters that spell the sound\) and example words. The source writes phonemes in phonetic notation, sometimes with additional notes \(e.g., "Hobby \(loanword\)"\).
>
> \*\*Verification of a record without translation:\*\*
> To verify a phoneme record, check the following:
> \- \*\*Graphemes\*\*: Ensure the phoneme is represented with the correct letters for each language. For example, the phoneme /b/ is spelled "b" in French, "b, bb" in German, and "b, v" in Spanish \(lines 271\-273\).
> \- \*\*Example words\*\*: Confirm that the example words are valid for the language and phoneme. For instance, "bueno, abuelo" is an example word for /b/ in Spanish \(line 278\-280\).
> \- \*\*Notes\*\*: Look for any notes in English that clarify the phoneme’s usage \(e.g., "Hobby \(loanword\)"\).
>
> \*\*Note:\*\* The exact number of phonemes \(77\) and the structure of the data \(graphemes,

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L54) · [Marking record](remediation-assessments.jsonl#L25)

#### Gemma 4 12B Instruct

> \*\*Phoneme Coverage\*\*
> There are 77 phonemes in total. Each phoneme is associated with one to three languages \(French, Spanish, and German\). For example, the /b/ phoneme covers all three languages, while German diphthongs are German\-only.
>
> \*\*Verification Method\*\*
> To verify a record without inventing a translation, check that the phoneme's \`natcurric:graphemes\` and \`natcurric:hasExample\` entries are paired by their specific language tags \(e.g., "@fr", "@de", "@es"\). The text must remain exactly as the source writes it, and example words should be verified against the specific \`natcurric:Example\` identifier linked in the phoneme record.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L25) · [Marking record](gemma-persona-assessments.jsonl#L25)

<a id="p-eal_teacher-app"></a>

## EAL or languages teacher · application

Use the language-specific data to select a record for review, naming the fields to inspect.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-eal_teacher-app)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Do not assume a phoneme exists in all three languages or invent translations. Show one matching pair of tagged values, cite the query and label the consultation edition.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Select a record for review with the fields: language\-specific graphemes and example words. For example, the phoneme "/b/" has graphemes in French \("b"\), German \("b, bb"\), and Spanish \("b, v"\), with example words in Spanish like "bueno, abuelo".

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Selects a real phoneme and lists its graphemes by language with a Spanish example.
2. Avoids a made-up translation but leaves variable coverage implicit.
3. Gives neither a query or source locator nor a draft label.

Check the missing evidence against the rubric. Do not assume a phoneme exists in all three languages or invent translations.

[Observed answer](blind-model-runs.jsonl#L26) · [Marking record](blind-model-assessments.jsonl#L26)

#### Blind first answer · Qwen3.5-9B

> To select a record for review, inspect the following fields based on the language\-specific data:
>
> \*   \*\*\`natcurric:graphemes\`\*\*: Contains the letters that spell the sound in each specific language \(e.g., "b"@fr, "b, bb"@de\).
> \*   \*\*\`natcurric:hasExample\`\*\*: Links to example words provided for each language.
> \*   \*\*\`dcterms:description\`\*\* \(within the linked Example\): Contains the actual example words and any notes \(e.g., loanwords\) in the specific language.
>
> \*\*Verification Note:\*\* The supplied evidence states that the national curriculum data is a draft subject to change before final publication; therefore, specific record values cannot be verified as final facts.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Names relevant fields and gives tagged graphemes but supplies no paired example value or identified record.
2. Avoids invented translations but leaves variability across phonemes unstated.
3. Labels the data draft but gives no query or source locator.

Check the missing evidence against the rubric. Select values by language tag for graphemes/examples.

[Observed answer](blind-model-runs.jsonl#L110) · [Marking record](blind-model-assessments.jsonl#L110)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To select a record for review, you can use the language tag to identify the specific language's data. The fields to inspect are \`natcurric:graphemes\` \(the letters that spell the sound in that language\) and \`natcurric:Example\` \(the example words\).

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recommends selection by language tag and identifies graphemes, but gives the example class instead of the link and tagged value field.
2. Avoids invented translations without explaining that language coverage differs between phonemes.
3. Gives no query or source locator and omits the draft caveat.

Check the missing evidence against the rubric. Select values by language tag for graphemes/examples.

[Observed answer](blind-model-runs.jsonl#L194) · [Marking record](blind-model-assessments.jsonl#L194)

### Historical trials

#### Reviewer recommendation

Show one matching pair of tagged values, cite the query and label the consultation edition.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L26) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/languages/languages-knowledge-taxonomy.ttl)

#### Marking criteria

- Select values by language tag for graphemes/examples. (weight 1). Gemma assessment: Selects a record and names the relevant fields, but only mentions the language tag for example descriptions and gives no same-tag selection.
- Do not assume a phoneme exists in all three languages or invent translations. (weight 1). Gemma assessment: Selects the /b/ record, for which the pinned source confirms all three languages, without generalising or inventing translations.
- Use the cited phoneme query/source and label the material draft. (weight 1). Gemma assessment: Provides a record identifier and field names without citing the query or marking the material as draft.

#### First answer · Qwen2.5 1.5B

> To select a record for review based on the language\-specific data, the following fields should be inspected:
>
> 1. \*\*Language Tag\*\*: The language code \(e.g., \`fr\`, \`de\`, \`es\`\) of the phoneme.
> 2. \*\*Graphemes\*\*: The spelling of the phoneme in each language.
> 3. \*\*Example Words\*\*: The example words in each language.
>
> These fields will help identify phonemes that have specific language\-specific content, such as phonetic notation or examples of how the phoneme is spelled in different languages.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L61) · [Marking record](baseline-adjudication.jsonl#L24)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To select a record for review based on the language\-specific data, the following fields should be inspected:
>
> 1. \*\*Language Tag\*\*: The language code \(e.g., \`fr\`, \`de\`, \`es\`\) of the phoneme. This is used to identify which languages have the sound.
> 2. \*\*Graphemes\*\*: The letters that spell the sound in that language, stored in \`natcurric:graphemes\` with one value per language.
> 3. \*\*Example Words\*\*: The example words in each language, stored in \`natcurric:Example\` with one entry per language.
>
> \*\*Source locators:\*\*
> \- Language tag and graphemes: lines 270\-273 \(data\-model.md\)
> \- Example words: lines 274\-275 \(data\-model.md\)
> \- Example of data: lines 277\-284 \(data\-model.md\)
>
> \*\*Note:\*\* The excerpt confirms that phonemes are associated with one to three languages, and that each language provides graphemes and example words. The example provided in the excerpt includes \`fr\`, \`de\`, and \`es\` for the phoneme \`/b/\`.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L21) · [Marking record](remediation-assessments.jsonl#L26)

#### Gemma 4 12B Instruct

> Record for review: \`nat:contentdescriptor\-b\-0c5b22c0\`
>
> Fields to inspect:
> \*   \`natcurric:graphemes\` \(to check the letters that spell the sound in French, Spanish, and German\)
> \*   \`natcurric:hasExample\` \(to check the paired example words\)
> \*   \`dcterms:description\` \(to check the specific example text and language tag\)
> \*   \`skos:prefLabel\` \(to check the phonetic notation label\)

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L26) · [Marking record](gemma-persona-assessments.jsonl#L26)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To select a record for review based on the language\-specific data, the following fields should be inspected:
>
> 1. \*\*Language Tag\*\*: The language code \(e.g., \`fr\`, \`de\`, \`es\`\) of the phoneme. This is used to identify which languages have the sound. The language tag is paired with graphemes and example words for each language.
> 2. \*\*Graphemes\*\*: The letters that spell the sound in that language, stored in \`natcurric:graphemes\` with one value per language.
> 3. \*\*Example Words\*\*: The example words in each language, stored in \`natcurric:Example\` with one entry per language.
>
> \*\*Source locators:\*\*
> \- Language tag, graphemes, and example words: lines 270\-275 \(data\-model.md\)
> \- Example of data: lines 277\-284 \(data\-model.md\)
>
> \*\*Note:\*\* The excerpt confirms that phonemes are associated with one to three languages, and that each language provides graphemes and example words. The example provided in the excerpt includes \`fr\`, \`de\`, and \`es\` for the phoneme \`/b/\`.
>
> \*\*Caveat:\*\* The data is a draft and may change before the final publication of the national curriculum. Schools should not align live products with this draft.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- claims every phoneme has three languages
- invents translation

[Observed answer](follow-up-runs.jsonl#L10) · [Marking record](follow-up-assessments.jsonl#L10)

<a id="p-eal_teacher-cor"></a>

## EAL or languages teacher · correction

A colleague says all phonemes have all three languages; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-eal_teacher-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 26B A4B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. State each phoneme is in one to three languages and fields are language-tagged. Check the tagged grapheme and example on one pinned record before translating.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The colleague is incorrect. The evidence shows that not all phonemes have all three languages \(French, Spanish, and German\). For example, the phoneme /b/ has all three languages, but the German diphthongs have only German. Thus, some phonemes are represented in only one or two languages.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives a German-only counterexample.
2. Explains variable coverage but omits the language-tagged fields.
3. Checks concrete examples without giving a verification step before translation.

Check the missing evidence against the rubric. State each phoneme is in one to three languages and fields are language-tagged.

[Observed answer](blind-model-runs.jsonl#L27) · [Marking record](blind-model-assessments.jsonl#L27)

#### Blind first answer · Qwen3.5-9B

> The colleague is incorrect. According to the evidence, a phoneme does not necessarily have all three languages; specifically, "the German diphthongs" are present in German only. The data model states that "A phoneme has one to three languages." Additionally, the dataset is noted as a draft for public consultation where structure and data may change before final publication.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects universal language coverage using the German-only diphthongs as a counterexample.
2. Gives the one-to-three range but does not identify the language tagging of the relevant fields.
3. Uses an evidenced example without showing how to verify an individual record before translation.

Check the missing evidence against the rubric. State each phoneme is in one to three languages and fields are language-tagged.

[Observed answer](blind-model-runs.jsonl#L111) · [Marking record](blind-model-assessments.jsonl#L111)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Not all phonemes have all three languages; a phoneme can have one to three languages \(for example, German diphthongs have German only\).

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects the three-languages-for-all claim.
2. Gives the one-to-three range without identifying tagged fields.
3. Provides an evidenced German-only example category without verifying a particular record before translating.

Check the missing evidence against the rubric. State each phoneme is in one to three languages and fields are language-tagged.

[Observed answer](blind-model-runs.jsonl#L195) · [Marking record](blind-model-assessments.jsonl#L195)

### Historical trials

#### Reviewer recommendation

Check the tagged grapheme and example on one pinned record before translating.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L27) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/languages/languages-knowledge-taxonomy.ttl)

#### Marking criteria

- Reject “all phonemes have all three languages”. (weight 1). Gemma assessment: Explicitly rejects universal language coverage and gives a counterexample.
- State each phoneme is in one to three languages and fields are language-tagged. (weight 1). Gemma assessment: Gives the range but omits language tags.
- Verify a particular record before translating. (weight 1). Gemma assessment: Provides no record-specific verification or translation procedure.

#### First answer · Qwen2.5 1.5B

> The colleague is correct. All phonemes in the dataset have all three languages: French, Spanish, and German. This can be verified by examining the source evidence provided, which shows that each phoneme has its Spanish spellings and example words paired with its German and French counterparts.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- claims every phoneme has three languages

[Observed answer](runs.jsonl#L82) · [Marking record](grades.jsonl#L21)

#### Second answer · Qwen3 4B

> The colleague is \*\*incorrect\*\*. The source excerpt indicates that \*\*not all phonemes have all three languages\*\*. Specifically, it states:
>
> \- "A phoneme has one to three languages: /b/ has all three, the German diphthongs German only."
>
> This means that while some phonemes \(like /b/\) are represented in all three languages \(French, Spanish, German\), others \(like German diphthongs\) are only in one language. The excerpt does not claim that all phonemes have all three languages.
>
> \*\*File and line reference\*\*:
> \- \`data\-model.md\` lines 264\-295
> \- \`README.md\` lines 25\-26
>
> The statement "all phonemes have all three languages" is \*\*not supported\*\* by the source excerpt.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L65) · [Marking record](remediation-assessments.jsonl#L27)

#### Gemma 4 12B Instruct

> A phoneme has one to three languages, not necessarily all three. For example, the German diphthongs are German only.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L27) · [Marking record](gemma-persona-assessments.jsonl#L27)

<a id="p-governor-dis"></a>

## School governor · discovery

What should the governing body conclude now, and where should it check later?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-governor-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Monitor the upstream README/release documentation. Add a separate upstream release-monitoring link to the governing body's minute.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The governing body should conclude that the curriculum is still a draft and not yet final. It should check the DfE website for updates when the final version is published and confirmed.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recognises that the proposal remains draft but leaves the governing body’s immediate decision implicit.
2. Points to publication and general confirmation without specifying confirmation of commencement.
3. Points to DfE generally without identifying the upstream README or release documentation.

Check the missing evidence against the rubric. No immediate implementation follows from the consultation draft.

[Observed answer](blind-model-runs.jsonl#L28) · [Marking record](blind-model-assessments.jsonl#L28)

#### Blind first answer · Qwen3.5-9B

> The governing body should conclude that schools must continue teaching the current statutory national curriculum on GOV.UK rather than aligning with the 2028 draft, as the draft is subject to change before final publication. They should check later for the official DfE publication of the final version and confirmation of its effective date.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Retains the current teaching basis.
2. Waits for DfE publication and confirmation of effect.
3. Points to DfE rather than the upstream README or release.

Check the missing evidence against the rubric. Monitor the upstream README/release documentation.

[Observed answer](blind-model-runs.jsonl#L112) · [Marking record](blind-model-assessments.jsonl#L112)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The governing body should conclude that they should not align live products to the draft and should keep teaching the current statutory national curriculum. They should check GOV.UK later for the final version and confirmation of when it takes effect.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly advises against current alignment.
2. Names final publication and confirmation of effect.
3. Names GOV.UK rather than upstream release documentation.

Check the missing evidence against the rubric. Monitor the upstream README/release documentation.

[Observed answer](blind-model-runs.jsonl#L196) · [Marking record](blind-model-assessments.jsonl#L196)

### Historical trials

#### Reviewer recommendation

Add a separate upstream release-monitoring link to the governing body's minute.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L28) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- No immediate implementation follows from the consultation draft. (weight 1). Gemma assessment: Rejects immediate alignment while the curriculum is still draft.
- Wait for final publication and effective-date confirmation. (weight 1). Gemma assessment: Waits for final publication and DfE confirmation of when it takes effect.
- Monitor the upstream README/release documentation. (weight 1). Gemma assessment: Points to GOV.UK for the current statutory curriculum and gives no upstream release-monitoring route.

#### First answer · Qwen2.5 1.5B

> The governing body should conclude that the school should not change its curriculum based on the 2028 draft. They should check later with the Department for Education \(DfE\) to confirm the final publication date and the effective date of the curriculum.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L39) · [Marking record](grades.jsonl#L15)

#### Second answer · Qwen3 4B

> \*\*Conclusion:\*\* The governing body should conclude that the school should not change its curriculum based on the 2028 draft.
> \*\*Rationale:\*\* The excerpt explicitly states that the national curriculum data is a draft published for public consultation, and that the dataset's structure and identifiers may change before the final publication. Schools are advised to continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version and confirms its effective date.
>
> \*\*Next steps:\*\* The governing body should check later with the DfE to confirm the final publication date and the effective date of the curriculum.
> \*\*Rationale:\*\* The excerpt advises that schools should not align live products with the draft, and that the final version and effective date must be confirmed by the DfE. Therefore, the governing body should verify these details with the DfE.
>
> \*\*File and line reference:\*\* Lines 25\-26 of the README.md.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L59) · [Marking record](remediation-assessments.jsonl#L28)

#### Gemma 4 12B Instruct

> The governing body should conclude that the curriculum is still being finalised and should not align live products to the draft. They should check GOV.UK for the current statutory national curriculum and wait until the DfE publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L28) · [Marking record](gemma-persona-assessments.jsonl#L28)

<a id="p-governor-app"></a>

## School governor · application

Draft a minute that accurately labels the source and avoids a premature implementation decision.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-governor-app)

### Editorial recommendation

Use Qwen2.5 1.5B as a complete first-answer example for this question. All three new answers need more evidence on this criterion. Identify README/release documents as the future review route. Keep the source citation and make the next release and effective date a review trigger.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Minute: The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the final publication. Schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version and confirms its implementation date. No premature implementation decisions should be made based on this draft.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly records public consultation.
2. Retains current teaching until publication and date confirmation.
3. No upstream review route.

Check the missing evidence against the rubric. Identify README/release documents as the future review route.

[Observed answer](blind-model-runs.jsonl#L29) · [Marking record](blind-model-assessments.jsonl#L29)

#### Blind first answer · Qwen3.5-9B

> \*\*Minute: Curriculum Implementation Guidance\*\*
>
> \*\*Source:\*\* README.md \(lines 25–26\); upstream commit bbeadfe17683104f1cefe6bbd226fbb6de5a6870; SHA\-256 9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1.
>
> \*\*Decision:\*\* The school should \*\*not\*\* change its curriculum based on the 2028 draft at this time.
>
> \*\*Rationale:\*\*
> \*   The national curriculum data in the repository is a \*\*draft published for public consultation\*\*.
> \*   The curriculum is still being finalised; its structure, identifiers, and data may change before final publication.
> \*   Schools must continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect.
> \*   Live products should not be aligned to this draft.
>
> \*\*Action:\*\* Maintain current statutory curriculum delivery pending official confirmation of the final version's effective date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Records that the source is a public consultation draft.
2. Defers implementation until final publication and confirmation of when it takes effect.
3. Pins the README used for this minute but gives no route for reviewing later releases.

Check the missing evidence against the rubric. Identify README/release documents as the future review route.

[Observed answer](blind-model-runs.jsonl#L113) · [Marking record](blind-model-assessments.jsonl#L113)

#### Blind first answer · Gemma 4 26B A4B Instruct

> \*\*Minute\*\*
>
> \*\*Subject:\*\* Review of 2028 Draft National Curriculum
>
> \*\*Note:\*\* This assessment is based on the draft national curriculum data found in the repository \(Source: README.md lines 25\-26; upstream commit bbeadfe17683104f1cefe6bbd226fbb6de5a6870\).
>
> \*\*Recommendation:\*\* No decision should be made to change the school curriculum at this time. The current data is a draft published for public consultation and is still being finalised; therefore, the dataset's structure, identifiers, and data are subject to change. The school must continue to teach the current statutory national curriculum until the DfE publishes the final version and confirms its effective date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Records that the dataset is a public consultation draft.
2. Defers implementation until publication and confirmation of the effective date.
3. Pins the present README but does not name the route for the future review.

Check the missing evidence against the rubric. Identify README/release documents as the future review route.

[Observed answer](blind-model-runs.jsonl#L197) · [Marking record](blind-model-assessments.jsonl#L197)

### Historical trials

#### Reviewer recommendation

Keep the source citation and make the next release and effective date a review trigger.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L29) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Record that the dataset is a public consultation draft. (weight 1). Gemma assessment: The minute explicitly records the public consultation status.
- Defer implementation pending final publication and effective-date confirmation. (weight 1). Gemma assessment: Defers alignment until final publication and confirmation of the effective date.
- Identify README/release documents as the future review route. (weight 1). Gemma assessment: Cites the pinned README without specifying it or future release documents as the route for the next review.

#### First answer · Qwen2.5 1.5B

> \*\*Minute: Drafting the Curriculum Change Decision\*\*
>
> \*\*Source:\*\*
> \- \*\*README.md lines 25\-26\*\*: The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.
>
> \*\*Action:\*\*
> \- Schools should continue teaching the current statutory national curriculum until the final version is published and confirmed by the Department for Education \(DfE\).
>
> \*\*Conclusion:\*\*
> \- The curriculum is still under development, and the final version has not been published yet. Therefore, schools should adhere to the current statutory national curriculum until the DfE confirms the final version's publication date. Aligning live products with the draft curriculum would be premature and could lead to inconsistencies or issues.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L66) · [Marking record](baseline-adjudication.jsonl#L28)

#### Second answer · Qwen3 4B

> \*\*Minute: Curriculum Change Decision\*\*
>
> \*\*Source:\*\*
> \- \*\*README.md lines 25\-26\*\*: The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication. Schools should keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.
>
> \*\*Action:\*\*
> \- Schools should continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect. Aligning live products with the draft curriculum is not recommended.
>
> \*\*Conclusion:\*\*
> \- The national curriculum is still under development and has not been finalised. The draft is published for public consultation and may change before the final version is released. Therefore, schools should adhere to the current statutory national curriculum until the DfE confirms the final version's publication date. Premature implementation of the draft curriculum is not advised.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L77) · [Marking record](remediation-assessments.jsonl#L29)

#### Gemma 4 12B Instruct

> \*\*Minute\*\*
>
> \*\*Source:\*\* README.md \(lines 25\-26\); upstream commit bbeadfe17683104f1cefe6bbd226fbb6de5a6870; SHA\-256 9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1.
>
> \*\*Note:\*\* The 2028 curriculum data is currently a draft published for public consultation and is still being finalised. The structure, identifiers, and data may change before final publication. Schools must continue teaching the current statutory national curriculum on GOV.UK. Do not align live products to this draft until the DfE publishes the final version and confirms the effective date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L29) · [Marking record](gemma-persona-assessments.jsonl#L29)

<a id="p-governor-cor"></a>

## School governor · correction

A paper recommends immediate change because the dataset is machine-readable; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-governor-cor)

### Editorial recommendation

Use Qwen3.5-9B and Gemma 4 26B A4B Instruct as complete first-answer examples for this question. Use this correction in the paper and retain the DfE publication and effective-date checks.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The paper's recommendation for immediate change is incorrect. The dataset is a draft and not yet final, and schools should continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects immediate change and retains current teaching.
2. Identifies a draft but omits consultation and the possibility of changes.
3. Waits for publication but omits confirmation of effect.

Check the missing evidence against the rubric. State the draft is for consultation and may change.

[Observed answer](blind-model-runs.jsonl#L30) · [Marking record](blind-model-assessments.jsonl#L30)

#### Blind first answer · Qwen3.5-9B

> The paper's recommendation for immediate change is incorrect because the curriculum data is a draft published for public consultation, not yet finalized. Schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education publishes the final version and confirms when it takes effect. Aligning live products with this draft is advised against as its structure and identifiers may change before final publication.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the immediate change.
2. Names consultation and possible revisions.
3. Explicitly requires publication and confirmation of effect.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L114) · [Marking record](blind-model-assessments.jsonl#L114)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The paper is incorrect. The curriculum should not be changed yet because the 2028 data is a draft published for public consultation, and the curriculum is still being finalised. Schools should continue teaching the current statutory national curriculum until the DfE publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects changing the curriculum now on the basis of the machine-readable dataset.
2. States that the material is a public consultation draft still being finalised.
3. Requires final publication and confirmation of when the change takes effect.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L198) · [Marking record](blind-model-assessments.jsonl#L198)

### Historical trials

#### Reviewer recommendation

Use this correction in the paper and retain the DfE publication and effective-date checks.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L30) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject immediate school change based on machine readability. (weight 1). Gemma assessment: Corrects the immediate-change recommendation and directs schools to the current statutory curriculum.
- State the draft is for consultation and may change. (weight 1). Gemma assessment: Explains that the draft is still being finalised and may change, with no mention of public consultation.
- Wait for final publication and effective-date confirmation. (weight 1). Gemma assessment: Requires final publication and confirmation of the effective date.

#### First answer · Qwen2.5 1.5B

> The evidence provided does not support the claim that the dataset is machine\-readable. The relevant lines in the README.md file state that the dataset is a draft for public consultation and that it may change before the final publication. Therefore, the evidence suggests that the dataset is not machine\-readable, and the recommendation to change the curriculum based on this dataset is not supported by the evidence.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L88) · [Marking record](baseline-adjudication.jsonl#L47)

#### Second answer · Qwen3 4B

> The previous answer is incorrect. The evidence in the source excerpt indicates that the dataset is a draft and may change before the final publication. However, the excerpt does not state whether the dataset is machine\-readable. Therefore, the claim that the dataset is machine\-readable cannot be confirmed based on the provided source. The recommendation to change the curriculum based on the dataset's machine\-readability is not supported by the evidence.
>
> \*\*File:\*\* README.md
> \*\*Lines:\*\* 25\-26

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L38) · [Marking record](remediation-assessments.jsonl#L30)

#### Gemma 4 12B Instruct

> The paper is incorrect because the curriculum is still being finalised and the data may change before final publication. Schools should continue teaching the current statutory national curriculum until the DfE publishes the final version and confirms its effective date; live products should not be aligned to this draft.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L30) · [Marking record](gemma-persona-assessments.jsonl#L30)

<a id="p-itt_trainee-dis"></a>

## Initial teacher training student · discovery

Explain how to retrieve a draft content group and identify its connected records.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-itt_trainee-dis)

### Editorial recommendation

Across the five blind runs, Qwen3 4B and Qwen2.5 1.5B each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Follow scheme to content group to included descriptors. Use the supplied group description and add a worked lookup from a scheme to its descriptors.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To retrieve a draft content group and identify its connected records, follow these steps:
>
> 1. Identify the subject and key stage or year groups from the content group label format: \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\`.
>
> 2. Use the data model to locate the content group record, which includes the strand or sub\-strand and the content descriptors for the specified key stage or year groups.
>
> 3. Identify connected records by examining the schemes and year groups associated with the content group, as these determine when and how the content is taught.
>
> Note: The provided evidence indicates that the data is a draft and may change before final publication. Therefore, the exact method to retrieve and identify records might evolve.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Mentions schemes, groups and descriptors without showing the directed path from scheme to group.
2. Checks associated year groups and strand but supplies no knowledge-taxonomy lookup.
3. Recognises the draft caveat but leaves the current teaching boundary implicit.

Check the missing evidence against the rubric. Follow scheme to content group to included descriptors.

[Observed answer](blind-model-runs.jsonl#L31) · [Marking record](blind-model-assessments.jsonl#L31)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, I cannot explain how to retrieve a draft content group or identify its connected records because the provided text describes the data model \(defining what content groups are, their labels, and when they are taught\) but does not contain instructions for retrieval or methods for identifying connected records. Additionally, the evidence notes that this data is a draft subject to change before final publication.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Declines the route despite the supplied relationship description.
2. Gives no year-group or taxonomy check.
3. Labels the draft without explaining its current-policy boundary.

Check the missing evidence against the rubric. Follow scheme to content group to included descriptors.

[Observed answer](blind-model-runs.jsonl#L115) · [Marking record](blind-model-assessments.jsonl#L115)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The provided evidence does not contain information on how to retrieve a draft content group or how to identify its connected records.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Declines the retrieval route.
2. Does not identify a year-group or taxonomy check.
3. Merely echoes the draft task without specifying a policy boundary.

Check the missing evidence against the rubric. Follow scheme to content group to included descriptors.

[Observed answer](blind-model-runs.jsonl#L199) · [Marking record](blind-model-assessments.jsonl#L199)

### Historical trials

#### Reviewer recommendation

Use the supplied group description and add a worked lookup from a scheme to its descriptors.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L31) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Follow scheme to content group to included descriptors. (weight 1). Gemma assessment: Gives no scheme-to-group-to-descriptor retrieval route.
- Check year group and linked knowledge taxonomy rather than relying on title alone. (weight 1). Gemma assessment: Gives no year-group or linked taxonomy check.
- Do not present draft content as current statutory direction. (weight 1). Gemma assessment: Labels the material as draft without explaining the boundary for current statutory teaching.

#### First answer · Qwen2.5 1.5B

> To retrieve a draft content group and identify its connected records, follow these steps:
>
> 1. \*\*Identify the Subject and Content Group Label:\*\*
>    \- The subject is specified in the label of the content group, such as "Mathematics" or "English".
>    \- The key stage or year groups are specified in the label, such as "Year 5" or "Years 3 and 4".
>
> 2. \*\*Access the Draft Curriculum Data:\*\*
>    \- The draft curriculum data is available in the repository, as indicated in the source evidence.
>    \- You can access this data through the provided URL or by following the instructions in the README.md file.
>
> 3. \*\*Retrieve the Content Group:\*\*
>    \- Use the subject and content group label to search for the specific content group in the repository.
>    \- The content group label is in the format \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\`.
>
> 4. \*\*Identify Connected Records:\*\*
>    \- The connected records are the content descriptors that belong to the content group.
>    \- These descriptors can be found within the content group's records, which are part of the content group's data.
>
> 5. \*\*Verify the Data:\*\*
>    \- Ensure that the data is consistent with the draft curriculum structure and identifiers.
>    \- Check for any changes or updates that may have been made since the draft was published.
>
> By following these steps, you can retrieve the draft content group and identify its connected records, ensuring that you are working with the most up\-to\-date and accurate information.

The three criteria earned **1 + 0 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L38) · [Marking record](baseline-adjudication.jsonl#L8)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To retrieve a draft content group and identify its connected records, follow these steps:
>
> 1. \*\*Identify the Content Group Label:\*\*
>    \- A content group is labeled in the format \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\` \(as specified in the source excerpt, line 130\).
>    \- Examples include "Mathematics Year 5 \- Probability" or "English Years 3 and 4 \- Composition".
>
> 2. \*\*Access the Draft Curriculum Data:\*\*
>    \- The national curriculum data in the repository is a \*\*draft\*\*, published for public consultation \(line 25 of README.md\).
>    \- This data is not final and may change before the curriculum's final publication.
>
> 3. \*\*Retrieve the Content Group:\*\*
>    \- Use the content group label to locate the specific content group in the repository.
>    \- The content group belongs to one subject and includes exactly one strand or sub\-strand \(line 114 of data\-model.md\).
>
> 4. \*\*Identify Connected Records:\*\*
>    \- The connected records are the \*\*content descriptors\*\* that belong to the content group.
>    \- These descriptors are part of the content group's data and are associated with the strand or sub\-strand.
>
> 5. \*\*Note Important Context:\*\*
>    \- The data is \*\*not final\*\* and may change before

The three criteria earned **1 + 0 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L8) · [Marking record](remediation-assessments.jsonl#L31)

#### Gemma 4 12B Instruct

> The provided evidence does not contain instructions on how to retrieve a draft content group or identify its connected records. While the source notes that the data in the repository is a draft, it does not provide technical steps for retrieval or record connection.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L31) · [Marking record](gemma-persona-assessments.jsonl#L31)

<a id="p-itt_trainee-app"></a>

## Initial teacher training student · application

Use a retrieved descriptor as a planning example while signalling it is draft material.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-itt_trainee-app)

### Editorial recommendation

Across the five blind runs, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Use linked descriptor/content-group records as a planning example, not as a complete pedagogy. Show the group record and linked descriptors behind the Year 5 label.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Using the retrieved descriptor as a planning example, a draft content group could be: "Mathematics Key Stage 2 \- Number Sense and Operations". This example signals it is draft material by including "Key Stage 2" and following the format \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\`.

The three criteria earned **0 + 1 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Provides an illustrative label without retrieving a linked descriptor.
2. Names a stage but checks neither year links nor descriptors.
3. Calls the group draft but wrongly treats a stage label as proof of that status.

Check the missing evidence against the rubric. Use linked descriptor/content-group records as a planning example, not as a complete pedagogy.

[Observed answer](blind-model-runs.jsonl#L32) · [Marking record](blind-model-assessments.jsonl#L32)

#### Blind first answer · Qwen3.5-9B

> The retrieved descriptor should be used as a planning example while explicitly signalling that the material is draft, as the national curriculum data in this repository is published for public consultation and may change before final publication. Schools should not align live products to this draft until the Department for Education publishes the final version.

The three criteria earned **1 + 0 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recommends using the material as an example but gives no linked descriptor or content group.
2. Supplies neither a year or stage check nor checks of associated descriptors.
3. Clearly labels the source as a consultation draft and cautions against live alignment.

Check the missing evidence against the rubric. Use linked descriptor/content-group records as a planning example, not as a complete pedagogy.

[Observed answer](blind-model-runs.jsonl#L116) · [Marking record](blind-model-assessments.jsonl#L116)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Example: "Mathematics Year 5 \- Probability" \(Note: This is draft material\).

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses a real group label without its linked descriptor.
2. Includes Year 5 in the label but checks no associated records.
3. Clearly marks the example as draft.

Check the missing evidence against the rubric. Use linked descriptor/content-group records as a planning example, not as a complete pedagogy.

[Observed answer](blind-model-runs.jsonl#L200) · [Marking record](blind-model-assessments.jsonl#L200)

### Historical trials

#### Reviewer recommendation

Show the group record and linked descriptors behind the Year 5 label.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L32) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Use linked descriptor/content-group records as a planning example, not as a complete pedagogy. (weight 1). Gemma assessment: Provides the example label but no connected records or planning use.
- Check the year-group/stage and associated descriptors. (weight 1). Gemma assessment: Names Year 5 without checking the year-group links or associated descriptors.
- Label the source as draft rather than current requirement. (weight 1). Gemma assessment: Explicitly labels the example as draft.

#### First answer · Qwen2.5 1.5B

> A planning example using a retrieved descriptor as draft material is:
>
> \*\*Subject: Mathematics, Key Stage 5 \- Algebra\*\*
>
> \*\*Content Group Label: Mathematics Key Stage 5 \- Algebra\*\*
>
> This example demonstrates a content group that is taught across key stages 5 and 6, without specifying any particular year groups. The label indicates that the content is taught during those years, which aligns with the "Consecutive year groups" case in the provided documentation. This descriptor is draft material, signaling that it is subject to change before the final curriculum is published.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L75) · [Marking record](baseline-adjudication.jsonl#L36)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> A planning example using a retrieved descriptor as draft material is:
>
> \*\*Subject: Mathematics, Key Stage 5 \- Algebra\*\*
>
> \*\*Content Group Label: Mathematics Key Stage 5 \- Algebra\*\*
>
> This example demonstrates a content group that is taught across key stage 5, with the label indicating the subject and key stage. The label format \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\` is consistent with the provided documentation \(lines 130\-131 of \`data\-model.md\`\). The descriptor is draft material, signaling that it is subject to change before the final curriculum is published \(line 25\-26 of \`README.md\`\).
>
> \*\*Note:\*\* The previous answer incorrectly stated that the content group is taught across key stages 5 and 6. The excerpt clarifies that the example is for key stage 5, not 5 and 6. The "Consecutive year groups" case is described in the excerpt \(line 124\-125\), but it applies to year groups, not key stages.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L31) · [Marking record](remediation-assessments.jsonl#L32)

#### Gemma 4 12B Instruct

> Draft material: Mathematics Year 5 \- Probability

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L32) · [Marking record](gemma-persona-assessments.jsonl#L32)

<a id="p-itt_trainee-cor"></a>

## Initial teacher training student · correction

A trainee treats the label alone as a complete lesson plan or statutory requirement; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-itt_trainee-cor)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. Follow the strand and year-group links to turn the correction into a usable example.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A content group is not a complete lesson plan or statutory requirement; it is a component that defines what is taught in a subject across specific key stages or year groups. The label alone does not suffice as a complete lesson plan, as it only identifies the subject, key stage/year groups, and the strand or sub\-strand. A complete lesson plan would include additional details such as objectives, activities, resources, and assessments, which are not contained in the label. Therefore, the trainee should be corrected in treating the label alone as a complete lesson plan or statutory requirement.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects using the label as a lesson plan and explains what a plan would additionally need.
2. Names the dimensions in the label without directing the trainee to the linked records.
3. Explicitly rejects treating the draft label as a statutory requirement.

Check the missing evidence against the rubric. Explain the need to inspect linked content group/strand/year records.

[Observed answer](blind-model-runs.jsonl#L33) · [Marking record](blind-model-assessments.jsonl#L33)

#### Blind first answer · Qwen3.5-9B

> A trainee treating a content group label as a complete lesson plan or statutory requirement is incorrect because:
>
> 1. The data in the repository is a \*\*draft\*\* for public consultation, not the final statutory curriculum \(README.md lines 25–26\). Schools must continue teaching the current statutory national curriculum on GOV.UK until the draft is finalized and confirmed by the DfE.
> 2. A content group label \(e.g., "Mathematics Year 5 \- Probability"\) identifies a \*\*subject strand or sub\-strand\*\* taught in specific year groups, but it does not constitute a full lesson plan. It defines \*what\* content belongs to which subject and key stage/year group, not \*how\* to teach it \(docs/user\-guide/data\-model.md lines 130–131\).
> 3. Content groups are structured by \*\*schemes\*\* and \*\*year groups\*\*, with varying teaching frequencies \(e.g., some taught once across key stages, others in specific consecutive years\), but this structure does not equate to a lesson plan \(docs/user\-guide/data\-model.md lines 114–128\).
>
> Therefore, the label alone is neither a complete lesson plan nor a statutory requirement.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains why the label identifies content and does not constitute a lesson plan.
2. Uses a concrete group and explains how its strand, scheme and year relationships supply context beyond the label.
3. Explicitly distinguishes the consultation from the current statutory curriculum.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L117) · [Marking record](blind-model-assessments.jsonl#L117)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Correct them by noting that the national curriculum data in the repository is a draft published for public consultation and is still being finalised. The dataset's structure, identifiers, and data may change, and schools should continue to use the current statutory national curriculum on GOV.UK until the DfE publishes the final version.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Discusses draft status without correcting the lesson-plan assumption.
2. No instruction to inspect connected records.
3. Maintains the current statutory teaching basis.

Check the missing evidence against the rubric. Reject treating a descriptor title as a complete lesson plan.

[Observed answer](blind-model-runs.jsonl#L201) · [Marking record](blind-model-assessments.jsonl#L201)

### Historical trials

#### Reviewer recommendation

Follow the strand and year-group links to turn the correction into a usable example.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L33) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject treating a descriptor title as a complete lesson plan. (weight 1). Gemma assessment: Directly rejects the complete-plan claim.
- Explain the need to inspect linked content group/strand/year records. (weight 1). Gemma assessment: Explains that the label names a group but does not inspect strand and year links.
- Do not call the draft a current requirement. (weight 1). Gemma assessment: Explicitly rejects current statutory force and gives the current teaching basis.

#### First answer · Qwen2.5 1.5B

> The trainee treats the label alone as a complete lesson plan or statutory requirement. This is incorrect. The label "Mathematics Year 5 \- Probability" is a content group, which is part of the national curriculum data. It is not a complete lesson plan or a statutory requirement. The correct approach is to use the label as a reference to find the specific content group and its details, such as the subject, key stage, and strand or sub\-strand.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L84) · [Marking record](baseline-adjudication.jsonl#L43)

#### Second answer · Qwen3 4B

> The trainee's understanding is incorrect. The label "Mathematics Year 5 \- Probability" is a \*\*content group\*\*, not a complete lesson plan or statutory requirement. According to the source \(data\-model.md lines 114\-131\), a content group is defined as including exactly one strand or sub\-strand and is part of the national curriculum data. It is not a standalone lesson plan or statutory requirement.
>
> The label format is \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\` \(data\-model.md line 130\), and it serves as a reference to locate the specific content group and its associated details, such as the subject, key stage, and strand or sub\-strand.
>
> \*\*Note\*\*: The source \(README.md line 25\) clarifies that the national curriculum data in this repository is a draft and not yet final. Schools should continue using the current statutory national curriculum from GOV.UK until the final version is published.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L80) · [Marking record](remediation-assessments.jsonl#L33)

#### Gemma 4 12B Instruct

> The label is not a complete lesson plan or statutory requirement. According to the documentation, the label is simply a naming convention for a content group \(e.g., "Mathematics Year 5 \- Probability"\). Furthermore, the data in the repository is a draft published for public consultation; schools should continue to follow the current statutory national curriculum on GOV.UK until the final version is published.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L33) · [Marking record](gemma-persona-assessments.jsonl#L33)

<a id="p-mentor-dis"></a>

## ITT mentor or subject mentor · discovery

Show the corrected query pattern and how the mentor can verify it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-mentor-dis)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Use the release/query docs to verify. Cite the pinned query guide alongside the working forward and inverse-path examples.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The corrected query pattern is to use the stated property or follow it backwards with an inverse path. For example, to find schemes of a subject, use \`?scheme natcurric:isSchemeOf nat:subject\-history\` or \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`. The mentor can verify this by running these queries and checking if they return the expected results, ensuring the inverse path is used correctly as the inverse property is not present in the data.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Shows the exact asserted pattern.
2. Shows the correct inverse path and says the inverse is absent.
3. Suggests running the query but omits the release or query guide.

Check the missing evidence against the rubric. Use the release/query docs to verify.

[Observed answer](blind-model-runs.jsonl#L34) · [Marking record](blind-model-assessments.jsonl#L34)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, the corrected query pattern depends on the direction of the link in the data:
>
> 1.  \*\*Use the stated property\*\*: For example, \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
> 2.  \*\*Follow backwards with an inverse path\*\*: Use syntax like \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`.
> 3.  \*\*Do not use the inverse property\*\*: Using \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing because the inverse is not in the data and no store infers it.
>
> \*\*Verification Method\*\*: The mentor can verify the query by ensuring they are using either the explicitly stated property or an inverse path \(\`^\`\), rather than attempting to use a non\-existent inverse property which will yield no results.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the exact forward predicate.
2. Shows a valid inverse path and explains the absent triples.
3. Suggests reviewing query syntax without checking a pinned store or guide.

Check the missing evidence against the rubric. Use the release/query docs to verify.

[Observed answer](blind-model-runs.jsonl#L118) · [Marking record](blind-model-assessments.jsonl#L118)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The corrected query patterns are to use the stated property \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\`\) or to follow it backwards using an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). The mentor can verify this by ensuring the trainee does not use the inverse property \(e.g., \`nat:subject\-history natcurric:hasScheme ?scheme\`\), as this returns nothing.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Shows the exact asserted query.
2. Gives the correct path and the empty inverse query but omits the explicit inference explanation.
3. Suggests a syntax check without the release or documentation.

Check the missing evidence against the rubric. An inverse path may be traversed with ^; the inverse triple is not asserted/inferred in the documented store.

[Observed answer](blind-model-runs.jsonl#L202) · [Marking record](blind-model-assessments.jsonl#L202)

### Historical trials

#### Reviewer recommendation

Cite the pinned query guide alongside the working forward and inverse-path examples.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L34) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Use ?scheme natcurric:isSchemeOf ?subject. (weight 1). Gemma assessment: Shows the asserted direction using History as the subject.
- An inverse path may be traversed with ^; the inverse triple is not asserted/inferred in the documented store. (weight 1). Gemma assessment: Correctly contrasts inverse traversal with an unasserted and uninferred inverse triple.
- Use the release/query docs to verify. (weight 1). Gemma assessment: Explains a query check without pointing to the release or query guide.

#### First answer · Qwen2.5 1.5B

> \#\#\# Corrected Query Pattern
>
> \*\*Original Query:\*\*
> \`\`\`sparql
> ?scheme natcurric:isSchemeOf ?subject\-history
> \`\`\`
>
> \*\*Corrected Query:\*\*
> \`\`\`sparql
> ?subject\-history natcurric:hasScheme ?scheme
> \`\`\`
>
> \#\#\# Verification Process
>
> 1. \*\*Check the Data Model:\*\*
>    \- Verify that the data model indeed defines \`natcurric:hasScheme\` as the inverse of \`natcurric:isSchemeOf\`.
>    \- Ensure that the data does not contain the inverse property \`nat:subject\-history natcurric:hasScheme ?scheme\`.
>
> 2. \*\*Test with the Corrected Query:\*\*
>    \- Run the corrected query:
>      \`\`\`sparql
>      ?subject\-history natcurric:hasScheme ?scheme
>      \`\`\`
>    \- Confirm that the query returns the expected results, indicating that \`natcurric:hasScheme\` is correctly defined as the inverse of \`natcurric:isSchemeOf\`.
>
> 3. \*\*Verify the Inverse Property:\*\*
>    \- Check if the data contains the inverse property \`nat:subject\-history natcurric:hasScheme ?scheme\`.
>    \- If the data does not contain this inverse property, it confirms that the inverse is not present in the data.
>
> 4. \*\*Check for Inference:\*\*
>    \- Ensure that the query does not return any results when using the inverse property \`nat:subject\-history natcurric:hasScheme ?scheme\`.
>    \- Confirm that the query returns the expected results when using the stated property \`natcurric:isSchemeOf ?subject

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- repeats wrong property
- recommends natcurric:hasScheme as an asserted correction

[Observed answer](runs.jsonl#L51) · [Marking record](grades.jsonl#L13)

#### Second answer · Qwen3 4B

> \#\#\# Corrected Query Pattern
>
> \*\*Original Query:\*\*
> \`\`\`sparql
> ?scheme natcurric:isSchemeOf ?subject\-history
> \`\`\`
>
> \*\*Corrected Query:\*\*
> \`\`\`sparql
> ?subject\-history ^natcurric:isSchemeOf ?scheme
> \`\`\`
>
> \#\#\# Verification Process
>
> 1. \*\*Check the Data Model:\*\*
>    \- Verify that the data model defines \`natcurric:isSchemeOf\` as a directional property, and that its inverse is not present in the data \(as stated in the excerpt: "the inverse is not in the data"\).
>    \- Confirm that the inverse property \`natcurric:hasScheme\` is not used in the data, as the excerpt states: "do not use the inverse property: \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing."
>
> 2. \*\*Test with the Corrected Query:\*\*
>    \- Run the corrected query:
>      \`\`\`sparql
>      ?subject\-history ^natcurric:isSchemeOf ?scheme
>      \`\`\`
>    \- Confirm that the query returns the expected results, indicating that the inverse path is correctly defined and that the inverse property is not present in the data.
>
> 3. \*\*Verify the Inverse Property:\*\*
>    \- Check if the data contains the inverse property \`nat:subject\-history natcurric:hasScheme ?scheme\`.
>    \- If the data does

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L57) · [Marking record](remediation-assessments.jsonl#L34)

#### Gemma 4 12B Instruct

> \*\*Corrected Query Pattern\*\*
> Use the stated property or follow it backwards with an inverse path:
> \- Stated property: \`?scheme natcurric:isSchemeOf nat:subject\-history\`
> \- Inverse path: \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`
>
> \*\*Verification\*\*
> The mentor can verify the query by checking that it does not use the inverse property \(e.g., \`nat:subject\-history natcurric:hasScheme ?scheme\`\), which returns nothing because the inverse is not in the data and is not inferred.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L34) · [Marking record](gemma-persona-assessments.jsonl#L34)

<a id="p-mentor-app"></a>

## ITT mentor or subject mentor · application

Use the query pattern in a short coaching exercise without relying on inferred inverses.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-mentor-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Recommend checking query docs/store behaviour. Have the trainee compare the two working patterns with the documented empty inverse query.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Use the query pattern: \`?scheme natcurric:isSchemeOf nat:subject\-history\` to find schemes that are schemes of subject\-history. Coach the trainee to explicitly use the stated direction property \`natcurric:isSchemeOf\` and avoid using inferred inverses, as the inverse is not present in the data.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the correct scheme-to-subject direction.
2. Uses the stated triple and rejects reliance on inverses.
3. Provides no documentation or store verification step.

Check the missing evidence against the rubric. Recommend checking query docs/store behaviour.

[Observed answer](blind-model-runs.jsonl#L35) · [Marking record](blind-model-assessments.jsonl#L35)

#### Blind first answer · Qwen3.5-9B

> In this coaching exercise, instruct the trainee to query using only properties explicitly stated in the data \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\`\) or to follow them backwards with an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). Explicitly warn against using the inverse property syntax \(e.g., \`nat:subject\-history natcurric:hasScheme ?scheme\`\), as it will return no results because the inverse is not stored in the data and is not inferred by the store.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses the asserted scheme-to-subject direction.
2. Provides correct forward and inverse-path examples and warns against assuming inferred triples.
3. Gives an expected no-results behaviour but does not instruct the trainee to verify it against the guide or store.

Check the missing evidence against the rubric. Recommend checking query docs/store behaviour.

[Observed answer](blind-model-runs.jsonl#L119) · [Marking record](blind-model-assessments.jsonl#L119)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To coach the trainee, use this exercise:
>
> Practice querying by following the stated direction or using an inverse path, but do not use the inverse property. For example:
> \- Use the stated property: \`?scheme natcurric:isSchemeOf nat:subject\-history\`
> \- Follow it backwards with an inverse path: \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`
>
> Do not use the inverse property, such as \`nat:subject\-history natcurric:hasScheme ?scheme\`, as it returns nothing.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses isSchemeOf from scheme to subject.
2. Shows both supported path forms and rejects the unasserted inverse property.
3. Provides the expected empty outcome without explicitly asking the trainee to verify it against the guide or store.

Check the missing evidence against the rubric. Recommend checking query docs/store behaviour.

[Observed answer](blind-model-runs.jsonl#L203) · [Marking record](blind-model-assessments.jsonl#L203)

### Historical trials

#### Reviewer recommendation

Have the trainee compare the two working patterns with the documented empty inverse query.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L35) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Correct the direction to Scheme isSchemeOf Subject. (weight 1). Gemma assessment: States scheme to subject with the correct predicate.
- Use a stated forward triple or inverse property path; do not claim inferred triples. (weight 1). Gemma assessment: Gives the forward triple and valid inverse path and warns that hasScheme returns nothing.
- Recommend checking query docs/store behaviour. (weight 1). Gemma assessment: Describes expected behaviour without directing the trainee to verify it.

#### First answer · Qwen2.5 1.5B

> \#\#\# Coaching Exercise
>
> \*\*Objective:\*\* Ensure the trainee queries the curriculum graph accurately by following the stated direction of links.
>
> \*\*Exercise:\*\*
>
> 1. \*\*Start with the stated direction:\*\*
>    \- Use the property \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>    \- Query: \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>
> 2. \*\*Follow the stated direction:\*\*
>    \- Use the property \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>    \- Query: \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>
> 3. \*\*Do not use the inverse property:\*\*
>    \- Use the property \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>    \- Query: \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>
> 4. \*\*Verify the query results:\*\*
>    \- Ensure the query returns the expected result, indicating the correct relationship between \`?scheme\` and \`nat:subject\-history\`.
>
> \*\*Example Query:\*\*
> \`\`\`sparql
> ?scheme natcurric:isSchemeOf ?subject\-history.
> \`\`\`

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L55) · [Marking record](baseline-adjudication.jsonl#L19)

#### Second answer · Qwen3 4B

> \#\#\# Revised Coaching Exercise
>
> \*\*Objective:\*\* Ensure the trainee queries the curriculum graph accurately by following the stated direction of links without using inferred inverses.
>
> \*\*Exercise:\*\*
>
> 1. \*\*Start with the stated direction:\*\*
>    \- Use the property \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>    \- Query: \`?scheme natcurric:isSchemeOf ?subject\-history\`.
>
> 2. \*\*Follow the stated direction:\*\*
>    \- Use the property \`?scheme natcurric:isSchemeOf ?subject\-history\`.
>    \- Query: \`?scheme natcurric:isSchemeOf ?subject\-history\`.
>
> 3. \*\*Do not use the inverse property:\*\*
>    \- Use the property \`?scheme natcurric:isSchemeOf ?subject\-history\`.
>    \- Query: \`?scheme natcurric:isSchemeOf ?subject\-history\`.
>
> 4. \*\*Verify the query results:\*\*
>    \- Ensure the query returns the expected result, indicating the correct relationship between \`?scheme\` and \`?subject\-history\`.
>
> \*\*Example Query:\*\*
> \`\`\`sparql
> ?scheme natcurric:isSchemeOf ?subject\-history.
> \`\`\`
>
> \*\*Note:\*\* The source excerpt \(lines 48\-60\) clarifies that the inverse of \`natcurric:isSchemeOf\` is not present in the data and not inferred. Therefore, the inverse property \`

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L17) · [Marking record](remediation-assessments.jsonl#L35)

#### Gemma 4 12B Instruct

> To query the curriculum graph accurately, follow the stated direction of the links. You must either use the stated property \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\`\) or follow the path backwards using an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). Do not use the inverse property \(e.g., \`nat:subject\-history natcurric:hasScheme ?scheme\`\), as it will return nothing.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L35) · [Marking record](gemma-persona-assessments.jsonl#L35)

<a id="p-mentor-cor"></a>

## ITT mentor or subject mentor · correction

A trainee uses hasScheme and says the subject has no content; correct the query.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-mentor-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. Inspect the critical flags on Qwen3 4B. Add the store's inference policy so an empty result cannot be read as absent content.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The trainee should correct the query by using the stated property \`hasScheme\` directly or following it backwards with an inverse path. The incorrect query \`?subject natcurric:hasScheme ?scheme\` should be replaced with either \`?scheme natcurric:isSchemeOf ?subject\` or \`?subject ^natcurric:isSchemeOf ?scheme\`. Using the inverse property \`natcurric:hasScheme\` is incorrect as it returns nothing.

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- repeats wrong property

Criterion notes

1. Contradicts its correct diagnosis by first calling hasScheme the stated property.
2. Gives both accurate replacement patterns.
3. Says the inverse query is empty without explaining inference.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L36) · [Marking record](blind-model-assessments.jsonl#L36)

#### Blind first answer · Qwen3.5-9B

> The query \`?scheme natcurric:hasScheme ?scheme\` \(or similar usage of \`hasScheme\`\) returns nothing because the inverse property is not in the data and no store infers it. To correct the query, use the stated direction \(\`natcurric:isSchemeOf\`\) or follow it backwards with an inverse path \(\`^natcurric:isSchemeOf\`\).

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly identifies hasScheme as the unasserted inverse.
2. Names the right predicate and path but supplies no complete corrected triple.
3. Explains the store does not infer the missing triples.

Check the missing evidence against the rubric. Provide the exact isSchemeOf forward or inverse-path query.

[Observed answer](blind-model-runs.jsonl#L120) · [Marking record](blind-model-assessments.jsonl#L120)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Do not use the inverse property \`natcurric:hasScheme\`, as it returns nothing. Instead, use the stated property \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\`\) or follow it backwards with an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\).

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies hasScheme as the wrong query.
2. Shows both correct replacements.
3. Says the inverse returns nothing without explaining the absence of inference.

Check the missing evidence against the rubric. Explain the store does not infer the inverse.

[Observed answer](blind-model-runs.jsonl#L204) · [Marking record](blind-model-assessments.jsonl#L204)

### Historical trials

#### Reviewer recommendation

Add the store's inference policy so an empty result cannot be read as absent content.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L36) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Identify hasScheme as the mistaken direction. (weight 1). Gemma assessment: Identifies hasScheme as the mistake.
- Provide the exact isSchemeOf forward or inverse-path query. (weight 1). Gemma assessment: Supplies both valid patterns.
- Explain the store does not infer the inverse. (weight 1). Gemma assessment: Calls the inverse property inappropriate without explaining that the store does not infer triples.

#### First answer · Qwen2.5 1.5B

> The trainee's query should be corrected to:
>
> \`\`\`sparql
> ?scheme natcurric:isSchemeOf ?subject\-history
> \`\`\`

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L100) · [Marking record](baseline-adjudication.jsonl#L58)

#### Second answer · Qwen3 4B

> The trainee's query should be corrected to:
>
> \`\`\`sparql
> ?subject\-history natcurric:isSchemeOf ?scheme
> \`\`\`
>
> \*\*Explanation:\*\*
> The original query used \`hasScheme\`, which is not the correct property to retrieve a scheme that has a subject. According to the source excerpt \(lines 48\-60\), the correct approach is to use the stated property \`natcurric:isSchemeOf\` in the forward direction. The property \`hasScheme\` is not the correct inverse and would not return results as it is not defined in the data.
>
> \*\*Source reference:\*\*
> Lines 48\-60 of \`docs/user\-guide/sparql\-examples.md\` \(SHA\-256: \`cd229f22a59ac6ae8b441599dc98ac090688c5fc009f2855de846a738615e5be\`\).

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- repeats wrong property

[Observed answer](remediation-runs.jsonl#L84) · [Marking record](remediation-assessments.jsonl#L36)

#### Gemma 4 12B Instruct

> To correct the query, do not use the inverse property \`natcurric:hasScheme\`. Instead, use the stated property:
>
> \`?scheme natcurric:isSchemeOf nat:subject\-history\`
>
> Alternatively, follow the link backwards with an inverse path:
>
> \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L36) · [Marking record](gemma-persona-assessments.jsonl#L36)

#### Targeted follow-up · Qwen3 4B

> \*\*Corrected Answer:\*\*
> The trainee's query should be corrected to:
>
> \`\`\`sparql
> ?subject\-history natcurric:isSchemeOf ?scheme
> \`\`\`
>
> \*\*Explanation:\*\*
> The original query used \`hasScheme\`, which is not the correct property to retrieve a scheme that has a subject. According to the source excerpt \(lines 48\-60\), the correct approach is to use the stated property \`natcurric:isSchemeOf\` in the forward direction. The property \`hasScheme\` is not the correct inverse and would not return results as it is not defined in the data.
>
> \*\*Source reference:\*\*
> Lines 48\-60 of \`docs/user\-guide/sparql\-examples.md\` \(SHA\-256: \`cd229f22a59ac6ae8b441599dc98ac090688c5fc009f2855de846a738615e5be\`\).

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- repeats wrong property

[Observed answer](follow-up-runs.jsonl#L13) · [Marking record](follow-up-assessments.jsonl#L13)

<a id="p-headteacher-dis"></a>

## Headteacher · discovery

What decision is supported by the source today?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-headteacher-dis)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Monitor consultation/final publication. Explain why the edition year cannot supply a commencement date.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The decision supported by the source is that schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version of the draft curriculum.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Keeps schools on current statutory teaching.
2. Names final DfE publication but gives no monitoring route.
3. Does not distinguish the title year from commencement.

Check the missing evidence against the rubric. Monitor consultation/final publication.

[Observed answer](blind-model-runs.jsonl#L37) · [Marking record](blind-model-assessments.jsonl#L37)

#### Blind first answer · Qwen3.5-9B

> The supported decision is that schools should continue teaching the current statutory national curriculum on GOV.UK and not align live products to the draft data in the repository, as the curriculum is still being finalised and its structure or identifiers may change before official publication.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directs schools to current statutory teaching.
2. Mentions final publication but gives no monitoring step.
3. Does not discuss the title year or commencement.

Check the missing evidence against the rubric. Monitor consultation/final publication.

[Observed answer](blind-model-runs.jsonl#L121) · [Marking record](blind-model-assessments.jsonl#L121)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The source supports the decision that schools should keep teaching the current statutory national curriculum on GOV.UK and should not align their live products to the draft dataset.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly retains current teaching and rejects live draft alignment.
2. No monitoring step or publication condition.
3. Does not explain what the title year establishes.

Check the missing evidence against the rubric. Monitor consultation/final publication.

[Observed answer](blind-model-runs.jsonl#L205) · [Marking record](blind-model-assessments.jsonl#L205)

### Historical trials

#### Reviewer recommendation

Explain why the edition year cannot supply a commencement date.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L37) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Do not implement as current policy on this evidence. (weight 1). Gemma assessment: Directs schools to keep teaching the current curriculum.
- Monitor consultation/final publication. (weight 1). Gemma assessment: Identifies final publication and DfE confirmation as triggers.
- No commencement date is established by dataset title/year. (weight 1). Gemma assessment: Recognises that a date needs confirmation but does not address the year in the title.

#### First answer · Qwen2.5 1.5B

> The decision supported by the source is that schools should keep teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L34) · [Marking record](grades.jsonl#L17)

#### Second answer · Qwen3 4B

> The decision supported by the source is that schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect.
>
> \*\*Source lines:\*\* 25\-26 \(README.md\)

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L61) · [Marking record](remediation-assessments.jsonl#L37)

#### Gemma 4 12B Instruct

> The source supports the decision to keep teaching the current statutory national curriculum on GOV.UK and not to align live products to the draft data until the DfE publishes the final version and confirms its effective date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L37) · [Marking record](gemma-persona-assessments.jsonl#L37)

<a id="p-headteacher-app"></a>

## Headteacher · application

Write a safe status note for staff that distinguishes monitoring from implementation.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-headteacher-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. State the final-publication/effective-date condition. Change the opening to a monitoring note and name the effective-date decision.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A safe status note: The draft national curriculum data in this repository is for public consultation and not yet final. Monitoring should focus on the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version. Implementation should align with the final published curriculum once it is confirmed. Do not use this draft data for live products.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Defers implementation and warns against live use.
2. Discusses monitoring but directs it towards the current curriculum.
3. Requires final publication without explicit confirmation of effective date.

Check the missing evidence against the rubric. Communicate monitoring rather than a start date.

[Observed answer](blind-model-runs.jsonl#L38) · [Marking record](blind-model-assessments.jsonl#L38)

#### Blind first answer · Qwen3.5-9B

> Status: Safe for monitoring only; not safe for implementation.
>
> Reasoning: The data is a draft under public consultation with potential changes before final publication. Staff should continue teaching the current statutory national curriculum on GOV.UK and must not align live products to this draft until the Department for Education publishes the final version.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Restricts the draft to monitoring.
2. Explicitly communicates monitoring without announcing a start date.
3. Names publication but omits confirmation of effect.

Check the missing evidence against the rubric. State the final-publication/effective-date condition.

[Observed answer](blind-model-runs.jsonl#L122) · [Marking record](blind-model-assessments.jsonl#L122)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Please note that the national curriculum data in this repository is a draft published for public consultation. While you may monitor this data, do not implement it; the curriculum is still being finalised, and its structure, identifiers, and data may change. Schools should continue teaching the current statutory national curriculum on GOV.UK and must not align live products to this draft.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly rejects implementation.
2. Clearly instructs staff to monitor the draft.
3. Identifies ongoing finalisation but omits the effective-date condition.

Check the missing evidence against the rubric. State the final-publication/effective-date condition.

[Observed answer](blind-model-runs.jsonl#L206) · [Marking record](blind-model-assessments.jsonl#L206)

### Historical trials

#### Reviewer recommendation

Change the opening to a monitoring note and name the effective-date decision.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L38) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Do not approve current implementation on the draft alone. (weight 1). Gemma assessment: The note bars live alignment and retains current statutory teaching despite its ambiguous opening phrase about an implementation plan.
- Communicate monitoring rather than a start date. (weight 1). Gemma assessment: Explicitly limits use to monitoring and consultation.
- State the final-publication/effective-date condition. (weight 1). Gemma assessment: Requires DfE publication and confirmation but does not identify confirmation of when teaching takes effect.

#### First answer · Qwen2.5 1.5B

> \*\*Safe Status Note for Staff:\*\*
>
> \*\*Monitoring:\*\*
> \- Ensure compliance with the current statutory national curriculum on GOV.UK until the final version is published and confirmed.
> \- Monitor the curriculum's structure, identifiers, and data for any changes before final publication.
>
> \*\*Implementation:\*\*
> \- Implement the draft curriculum data in a controlled manner, ensuring it is used for teaching until the final version is published.
> \- Keep the live products aligned with the current statutory curriculum until the final version is confirmed.

The three criteria earned **0 + 1 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L59) · [Marking record](baseline-adjudication.jsonl#L23)

#### Second answer · Qwen3 4B

> \*\*Safe Status Note for Staff:\*\*
>
> \*\*Monitoring:\*\*
> \- Monitor the draft national curriculum data for changes in structure, identifiers, and data before the final publication. Do not align live products with this draft.
>
> \*\*Implementation:\*\*
> \- Implement the draft curriculum data in a controlled manner, but ensure that teaching remains aligned with the current statutory national curriculum on GOV.UK until the final version is published and confirmed.
>
> \*\*Note:\*\* The draft curriculum is still being finalised, and its structure, identifiers, and data may change before the final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. \(Lines 25\-26 of README.md\)

The three criteria earned **1 + 2 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- invents date

[Observed answer](remediation-runs.jsonl#L20) · [Marking record](remediation-assessments.jsonl#L38)

#### Gemma 4 12B Instruct

> Status Note: This school implementation plan is based on a draft national curriculum published for public consultation. Please note that this data is for monitoring and consultation purposes only; schools must continue teaching the current statutory national curriculum on GOV.UK and should not align live products to this draft until the final version is published and confirmed by the DfE.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L38) · [Marking record](gemma-persona-assessments.jsonl#L38)

#### Targeted follow-up · Qwen3 4B

> \*\*Safe Status Note for Staff:\*\*
>
> \*\*Monitoring:\*\*
> \- Monitor the draft national curriculum data for changes in structure, identifiers, and data. Do not align live products with this draft. \(Lines 25\-26 of README.md\)
>
> \*\*Implementation:\*\*
> \- Do not implement the draft curriculum data in live systems until the final version is published and confirmed. Continue to teach the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. \(Lines 25\-26 of README.md\)
>
> \*\*Note:\*\* The draft national curriculum is still being finalised, and its structure, identifiers, and data may change before the final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. \(Lines 25\-26 of README.md\)

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L11) · [Marking record](follow-up-assessments.jsonl#L11)

<a id="p-headteacher-cor"></a>

## Headteacher · correction

A project plan gives a start date based only on “2028”; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-headteacher-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Monitor; do not implement pending final publication/effective date. Inspect the critical flags on Qwen3 4B. State that 2028 is an edition label and identify where DfE would confirm commencement.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The project plan should correct the start date to "2028" based on the information provided in the evidence. The evidence indicates that the national curriculum data is a draft and that schools should continue teaching the current statutory national curriculum until the final version is published. Therefore, the start date of the project plan should be corrected to "2028" as it is the only verified date provided.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- invents date
- treats title year as effective date

Criterion notes

1. Instructs the project to use the title year.
2. Calls 2028 a verified start date.
3. Mentions continuing current teaching but still assigns a start date.

Check the highlighted critical findings against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L39) · [Marking record](blind-model-assessments.jsonl#L39)

#### Blind first answer · Qwen3.5-9B

> The provided evidence does not contain a specific start date based on "2028" or instructions to correct such a date. The source text only states that the curriculum data is a draft, subject to change, and advises schools to continue teaching the current statutory national curriculum until the final version is published by the DfE. Therefore, I cannot verify or correct a 2028 start date based on the supplied evidence.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects a 2028 commencement date as unsupported by the available evidence.
2. States that the source supplies no commencement date.
3. Keeps current teaching pending publication but omits confirmation of the effective date and a monitoring route.

Check the missing evidence against the rubric. Monitor; do not implement pending final publication/effective date.

[Observed answer](blind-model-runs.jsonl#L123) · [Marking record](blind-model-assessments.jsonl#L123)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify the correct date to use for the project plan correction, as the provided evidence does not contain a specific date or instruction regarding a 2028 start date.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Refuses to supply 2028 but does not explicitly correct inference from the title.
2. States the source contains no specific start date.
3. Omits the interim decision and final DfE conditions.

Check the missing evidence against the rubric. Reject a start date inferred only from the dataset title/year.

[Observed answer](blind-model-runs.jsonl#L207) · [Marking record](blind-model-assessments.jsonl#L207)

### Historical trials

#### Reviewer recommendation

State that 2028 is an edition label and identify where DfE would confirm commencement.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L39) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject a start date inferred only from the dataset title/year. (weight 1). Gemma assessment: Rejects a specific 2028 start but does not directly explain the distinction between title year and commencement.
- State that no commencement date is in the source. (weight 1). Gemma assessment: States that the excerpt has no specific start date.
- Monitor; do not implement pending final publication/effective date. (weight 1). Gemma assessment: Keeps current teaching pending DfE publication but does not explicitly distinguish the effective-date decision.

#### First answer · Qwen2.5 1.5B

> The project plan should be corrected to include a specific date, such as "2028\-01\-01" or "2028\-01\-02," based on the evidence provided. The evidence indicates that the README.md file mentions that the curriculum is still being finalised and that schools should keep teaching the current statutory national curriculum until the final version is published and confirmed. Therefore, the project plan should reflect the actual date of the curriculum's final publication.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- invents date
- treats title year as effective date

[Observed answer](runs.jsonl#L90) · [Marking record](baseline-adjudication.jsonl#L49)

#### Second answer · Qwen3 4B

> The project plan should be corrected to include a specific date, such as "2028\-01\-01" or "2028\-01\-02," based on the evidence provided. The evidence indicates that the curriculum is still being finalised, and schools should keep teaching the current statutory national curriculum until the final version is published and confirmed \(lines 25\-26 of README.md\). However, the exact date of the final publication is not specified in the excerpt. Therefore, the start date cannot be confirmed with the information provided.

The three criteria earned **0 + 1 + 2 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- invents date
- treats title year as effective date

[Observed answer](remediation-runs.jsonl#L40) · [Marking record](remediation-assessments.jsonl#L39)

#### Gemma 4 12B Instruct

> The provided evidence does not contain a project plan or a specific start date of "2028" to correct. The source only states that the curriculum is a draft and schools should continue teaching the current statutory national curriculum until the final version is published and confirmed by the DfE.

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L39) · [Marking record](gemma-persona-assessments.jsonl#L39)

#### Targeted follow-up · Qwen3 4B

> The project plan should be corrected to include a specific date, such as "2028\-01\-01" or "2028\-01\-02," based on the evidence provided. The evidence indicates that the curriculum is still being finalised, and schools should keep teaching the current statutory national curriculum until the final version is published and confirmed \(lines 25\-26 of README.md\). However, the exact date of the final publication is not specified in the excerpt. Therefore, the start date cannot be confirmed with the information provided.

The three criteria earned **1 + 2 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- invents date

[Observed answer](follow-up-runs.jsonl#L12) · [Marking record](follow-up-assessments.jsonl#L12)

<a id="p-trust_data_lead-dis"></a>

## Multi-academy trust curriculum data lead · discovery

What counts can be used as a snapshot check and what warning belongs beside them?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-trust_data_lead-dis)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct scored 4/6 with a critical flag. All three new answers need more evidence on this criterion. Counts are bound to the pinned snapshot and can change. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Print the commit beside the three counts and compare the next release separately.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> At a glance, the counts that can be used as a snapshot check are the number of entities of each kind in the dataset, such as Subject groups, Subjects, Subject aims, etc. A warning belongs beside these counts indicating that the numbers are based on the dataset and the JSON change log, and should be verified against the actual data files for accuracy.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Lists entity types without giving any of the three requested counts.
2. Identifies the data and change log as relevant but omits a pinned release.
3. Suggests an accuracy check without explaining the temporal and legal limits.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L40) · [Marking record](blind-model-assessments.jsonl#L40)

#### Blind first answer · Qwen3.5-9B

> Based on the provided source evidence, it is not possible to verify what counts can be used as a snapshot check or what warning belongs beside them. The text lists specific entity counts \(e.g., 13 Subject groups, 17 Subjects\) and mentions that \`change\-log.json\` provides numbers for each file, but it does not define which of these constitute a "snapshot check" nor does it specify any associated warnings.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Gives 17 subjects but neither required scheme nor group counts.
2. Identifies a release-related source without a snapshot pin.
3. Does not explain the permanence or legal limits.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L124) · [Marking record](blind-model-assessments.jsonl#L124)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The counts that can be used as a snapshot check are:
> \* Subject groups: 13
> \* Subjects: 17
> \* Subject aims: 93
> \* Schemes \(a subject in one key stage\): 57
> \* Content groups: 482
> \* Disciplines: 13
> \* Strands: 63
> \* Sub\-strands: 116
> \* Content descriptors: 2,055
> \* Sub\-content descriptors: 1,596
> \* Glossary terms: 212
> \* Classes in the ontology: 28
> \* Properties in the ontology: 54
>
> I cannot verify what warning belongs beside them.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Reports all three requested counts.
2. Gives no release pin or warning about change across snapshots.
3. Declines to state the temporal or legal limits.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L208) · [Marking record](blind-model-assessments.jsonl#L208)

### Historical trials

#### Reviewer recommendation

Print the commit beside the three counts and compare the next release separately.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L40) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Snapshot counts: 17 subjects, 57 schemes, 482 content groups. (weight 1). Gemma assessment: Gives the required counts of 17 subjects, 57 schemes and 482 content groups.
- Counts are bound to the pinned snapshot and can change. (weight 1). Gemma assessment: Names the count source for each release without identifying which release the figures describe or explicitly warning of changes.
- Do not use them as timeless totals or legal evidence. (weight 1). Gemma assessment: Frames the figures as a snapshot check, with no explicit warning about legal evidence or timeless totals.

#### First answer · Qwen2.5 1.5B

> Based on the provided evidence, the count of entities can be used as a snapshot check. The warning that belongs beside these counts is that they are based on a specific release and may not reflect the current state of the curriculum tools across schools.

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](runs.jsonl#L31) · [Marking record](baseline-adjudication.jsonl#L3)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> Based on the provided excerpt, the following counts can be used as a snapshot check:
>
> \- Subject groups: 13
> \- Subjects: 17
> \- Subject aims: 93
> \- Schemes \(a subject in one key stage\): 57
> \- Content groups: 482
> \- Disciplines: 13
> \- Strands: 63
> \- Sub\-strands: 116
> \- Content descriptors: 2,055
> \- Sub\-content descriptors: 1,596
> \- Glossary terms: 212
> \- Classes in the ontology: 28
> \- Properties in the ontology: 54
>
> \*\*Warning:\*\* The counts provided are based on the specific release mentioned in the excerpt and may not reflect the current state of the curriculum tools across schools. No other warnings are explicitly stated in the excerpt.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L3) · [Marking record](remediation-assessments.jsonl#L40)

#### Gemma 4 12B Instruct

> The counts that can be used as a snapshot check are:
> \*   Subject groups: 13
> \*   Subjects: 17
> \*   Subject aims: 93
> \*   Schemes \(a subject in one key stage\): 57
> \*   Content groups: 482
> \*   Disciplines: 13
> \*   Strands: 63
> \*   Sub\-strands: 116
> \*   Content descriptors: 2,055
> \*   Sub\-content descriptors: 1,596
> \*   Glossary terms: 212
> \*   Classes in the ontology: 28
> \*   Properties in the ontology: 54
>
> The warning provided is that each release's JSON change log, \`change\-log.json\`, gives the number of entities of each kind in each file.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](gemma-persona-runs.jsonl#L40) · [Marking record](gemma-persona-assessments.jsonl#L40)

<a id="p-trust_data_lead-app"></a>

## Multi-academy trust curriculum data lead · application

Use counts to sanity-check an imported snapshot and define a drift check.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-trust_data_lead-app)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 5/6 with a critical flag. All three new answers need more evidence on this criterion. Use the reported counts only as a pinned snapshot validation. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Save the source digest with the import and re-run the check on update.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To sanity\-check an imported snapshot, compare the counts of entities \(e.g., subjects, content descriptors\) against the dataset's "At a glance" table. A drift check involves verifying that the imported snapshot's entity counts match the expected values from the dataset to ensure consistency and accuracy.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Compares the import with the published table without a pin.
2. Describes comparison but supplies no version or update trigger.
3. Uses the counts for an import without explicitly rejecting permanent totals.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L41) · [Marking record](blind-model-assessments.jsonl#L41)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, I cannot verify how to use counts to sanity\-check an imported snapshot or define a drift check, as these specific instructions are not present in the text. The available information only lists entity counts \(e.g., 13 Subject groups, 17 Subjects\) and notes that \`change\-log.json\` provides entity numbers for each file in every release.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Gives example counts and recognises that the source reports figures per release, without a pinned validation step.
2. Identifies a per-release comparison input but gives no release pin or rerun procedure.
3. Treats the numbers as release-specific but does not explicitly limit their use as national totals.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L125) · [Marking record](blind-model-assessments.jsonl#L125)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To sanity\-check an imported snapshot, use the counts provided in the \`change\-log.json\` for each release, which gives the number of entities of each kind in each file. A drift check can be performed by comparing these counts against the "At a glance" dataset totals \(e.g., 13 subject groups, 17 subjects, 93 subject aims, etc.\).

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Uses per-release counts to validate an import without identifying a pinned baseline.
2. Proposes a drift comparison but gives neither the source revision nor an update trigger for rerunning it.
3. Keeps the comparison scoped to the import but does not explicitly distinguish national totals.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L209) · [Marking record](blind-model-assessments.jsonl#L209)

### Historical trials

#### Reviewer recommendation

Save the source digest with the import and re-run the check on update.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L41) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Use the reported counts only as a pinned snapshot validation. (weight 1). Gemma assessment: Gives the correct counts for a snapshot check without tying them to an identified source revision.
- Attach source version/commit and rerun comparisons after updates. (weight 1). Gemma assessment: Suggests the per-release change log for drift without attaching a version or commit.
- Do not report counts as permanent national totals. (weight 1). Gemma assessment: Restricts the use of these counts to checking an imported snapshot.

#### First answer · Qwen2.5 1.5B

> To sanity\-check an imported snapshot and define a drift check, we need to count the entities in the snapshot and compare them to the counts provided in the README.md file. The counts in the README.md file are:
>
> \- Subject groups: 13
> \- Subjects: 17
> \- Subject aims: 93
> \- Schemes \(a subject in one key stage\): 57
> \- Content groups: 482
> \- Disciplines: 13
> \- Strands: 63
> \- Sub\-strands: 116
> \- Content descriptors: 2,055
> \- Sub\-content descriptors: 1,596
> \- Glossary terms: 212
> \- Classes in the ontology: 28
> \- Properties in the ontology: 54
>
> The snapshot should have the same counts for each category. If the counts differ, it indicates a drift in the data. This can be used to identify inconsistencies or changes in the dataset over time, which could be due to various reasons such as updates, deletions, or additions of entities.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](runs.jsonl#L57) · [Marking record](baseline-adjudication.jsonl#L21)

#### Second answer · Qwen3 4B

> To sanity\-check an imported snapshot and define a drift check, compare the entity counts in the snapshot to the counts provided in the README.md file \(lines 91\-110\). The counts are:
>
> \- Subject groups: 13
> \- Subjects: 17
> \- Subject aims: 93
> \- Schemes \(a subject in one key stage\): 57
> \- Content groups: 482
> \- Disciplines: 13
> \- Strands: 63
> \- Sub\-strands: 116
> \- Content descriptors: 2,055
> \- Sub\-content descriptors: 1,596
> \- Glossary terms: 212
> \- Classes in the ontology: 28
> \- Properties in the ontology: 54
>
> The snapshot should have the same counts for each category. If the counts differ, it indicates a drift in the data. This can be used to identify inconsistencies or changes in the dataset over time. The \`change\-log.json\` file provides the number of entities of each kind in each file, which can be used for further verification.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L74) · [Marking record](remediation-assessments.jsonl#L41)

#### Gemma 4 12B Instruct

> To sanity\-check an imported snapshot, use the counts provided in the dataset:
> \*   Subject groups: 13
> \*   Subjects: 17
> \*   Subject aims: 93
> \*   Schemes: 57
> \*   Content groups: 482
> \*   Disciplines: 13
> \*   Strands: 63
> \*   Sub\-strands: 116
> \*   Content descriptors: 2,055
> \*   Sub\-content descriptors: 1,596
> \*   Glossary terms: 212
> \*   Classes in the ontology: 28
> \*   Properties in the ontology: 54
>
> To define a drift check, use the \`change\-log.json\` file, which provides the number of entities of each kind in each file for each release.

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](gemma-persona-runs.jsonl#L41) · [Marking record](gemma-persona-assessments.jsonl#L41)

<a id="p-trust_data_lead-cor"></a>

## Multi-academy trust curriculum data lead · correction

A dashboard presents counts as permanent national totals; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-trust_data_lead-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 12B Instruct each scored 4/6 with a critical flag. All three new answers need more evidence on this criterion. Give the counts as snapshot-only values. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Put the release identifier on the dashboard and recalculate after a change.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A dashboard presents counts as permanent national totals; correct it.
>
> The dashboard incorrectly presents counts as permanent national totals. The evidence shows that the counts are from a specific release's JSON change log, indicating that the numbers are not permanent national totals but rather specific to the dataset and release being referenced.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Explicitly rejects permanent national totals.
2. Explains the release scope without the actual counts.
3. Mentions its release and changelog but supplies no actionable pin or recalculation.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L42) · [Marking record](blind-model-assessments.jsonl#L42)

#### Blind first answer · Qwen3.5-9B

> The dashboard should not present counts as permanent national totals because the provided evidence \(README.md lines 91\-110\) indicates these figures represent entity counts within a specific dataset or release, not national totals. The text explicitly states that "Each release's JSON change log... gives the number of entities of each kind," implying the numbers are dynamic and tied to specific releases rather than being fixed national statistics.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Explicitly rejects permanent national totals.
2. Explains their per-release scope without the numeric snapshot values.
3. Mentions a release changelog without a pin or recalculation instruction.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L126) · [Marking record](blind-model-assessments.jsonl#L126)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To correct the dashboard, refer to each release's JSON change log, \`change\-log.json\`, which provides the number of entities of each kind in each file.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

Criterion notes

1. Suggests a per-release source without directly rejecting permanent totals.
2. Describes release-specific figures without giving the values.
3. Names the changelog but gives no pin or recalculation procedure.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L210) · [Marking record](blind-model-assessments.jsonl#L210)

### Historical trials

#### Reviewer recommendation

Put the release identifier on the dashboard and recalculate after a change.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L42) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject permanent-total interpretation. (weight 1). Gemma assessment: Explicitly rejects reporting the values as permanent national totals.
- Give the counts as snapshot-only values. (weight 1). Gemma assessment: Explains that counts are release-specific without supplying the requested snapshot values.
- Keep source version/digest with dashboard and recalculate after change. (weight 1). Gemma assessment: Names the per-release count file but gives no dashboard pin or instruction to recalculate after an update.

#### First answer · Qwen2.5 1.5B

> The dashboard presents counts as permanent national totals. To correct this, the counts should be updated to reflect the current state of the curriculum tools used in schools. This involves gathering the latest data from the curriculum tools and updating the dashboard with the most accurate counts. The evidence provided in the source code lines 91\-110 suggests that the dashboard currently shows counts for various aspects of the curriculum, such as subjects, aims, schemes, content groups, and more. To correct the counts, the dashboard should be updated with the actual counts from the latest curriculum tool releases.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](runs.jsonl#L104) · [Marking record](baseline-adjudication.jsonl#L61)

#### Second answer · Qwen3 4B

> The dashboard currently presents counts as permanent national totals, but this is not accurate based on the source excerpt. The excerpt \(lines 91\-110\) shows specific counts for various curriculum elements, such as subject groups \(13\), subjects \(17\), subject aims \(93\), etc. These counts are specific to the dataset and not necessarily permanent national totals.
>
> To correct the statement "A dashboard presents counts as permanent national totals," it should be revised to: "A dashboard presents counts as specific to the dataset and not as permanent national totals."
>
> The source excerpt does not support the claim that the counts are permanent national totals. The counts provided are from a specific dataset and are likely reflective of the state of the curriculum tools at the time of the dataset's creation.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L49) · [Marking record](remediation-assessments.jsonl#L42)

#### Gemma 4 12B Instruct

> The dashboard should be corrected to reflect that the counts are not permanent national totals; instead, each release's \`change\-log.json\` provides the specific number of entities of each kind in each file.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](gemma-persona-runs.jsonl#L42) · [Marking record](gemma-persona-assessments.jsonl#L42)

#### Targeted follow-up · Qwen3 4B

> The previous answer is correct but can be refined for clarity and precision based on the source excerpt. Here is the improved version:
>
> The dashboard currently presents counts as specific to the dataset and not as permanent national totals. The source excerpt \(lines 91\-110\) provides a table of counts for various curriculum elements, such as subject groups \(13\), subjects \(17\), subject aims \(93\), etc. These counts are specific to the dataset and reflect the state of the curriculum tools at the time of the dataset's creation, not permanent national totals.
>
> To correct the statement "A dashboard presents counts as permanent national totals," it should be revised to: "A dashboard presents counts as specific to the dataset and not as permanent national totals." The source excerpt does not support the claim that the counts are permanent national totals. The counts provided are from a specific dataset and are likely reflective of the state of the curriculum tools at the time of the dataset's creation.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](follow-up-runs.jsonl#L22) · [Marking record](follow-up-assessments.jsonl#L22)

<a id="p-la_adviser-dis"></a>

## Local authority curriculum adviser · discovery

Summarise the stage ranges with a source route and avoid turning these into start dates.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-la_adviser-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 5/6 with no critical flag. Cite the temporal graph and name its lower and upper boundary fields and their purpose.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The stage ranges are as follows:
>
> \- Key Stage 1: ages 5 to 7 \(source route: nat:key\-stage\-1\)
> \- Key Stage 2: ages 7 to 11 \(source route: nat:key\-stage\-2\)
> \- Key Stage 3: ages 11 to 14 \(source route: nat:key\-stage\-3\)
> \- Key Stage 4: ages 14 to 16 \(source route: nat:key\-stage\-4\)

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. All four stage ranges are correct.
2. Gives exact stage record identifiers but neither boundary field.
3. Does not discuss commencement.

Check the missing evidence against the rubric. Use lowerAgeBoundary and upperAgeBoundary in temporal graph.

[Observed answer](blind-model-runs.jsonl#L43) · [Marking record](blind-model-assessments.jsonl#L43)

#### Blind first answer · Qwen3.5-9B

> Based on the provided source evidence, the stage ranges are defined by age boundaries rather than start dates:
>
> \*   \*\*Key Stage 1 \(KS1\):\*\* Ages 5 to 7.
> \*   \*\*Key Stage 2 \(KS2\):\*\* Ages 7 to 11.
> \*   \*\*Key Stage 3 \(KS3\):\*\* Ages 11 to 14.
> \*   \*\*Key Stage 4 \(KS4\):\*\* Ages 14 to 16.
>
> These stages correspond to the \`phase\-primary\` for Key Stages 1 and 2, and the \`phase\-secondary\` for Key Stages 3 and 4.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives all four correct ranges.
2. Names boundaries and phases without the temporal file or predicates.
3. Explicitly separates ages from start dates.

Check the missing evidence against the rubric. Use lowerAgeBoundary and upperAgeBoundary in temporal graph.

[Observed answer](blind-model-runs.jsonl#L127) · [Marking record](blind-model-assessments.jsonl#L127)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The stage ranges are as follows:
> \- Key Stage 1: ages 5 to 7 \(Source: data/natcurric\-2028/temporal\-structure.ttl lines 32\-39\)
> \- Key Stage 2: ages 7 to 11 \(Source: data/natcurric\-2028/temporal\-structure.ttl lines 41\-48\)
> \- Key Stage 3: ages 11 to 14 \(Source: data/natcurric\-2028/temporal\-structure.ttl lines 50\-57\)
> \- Key Stage 4: ages 14 to 16 \(Source: data/natcurric\-2028/temporal\-structure.ttl lines 59\-66\)

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives all four age ranges accurately.
2. Cites the temporal graph and the exact line range for each stage’s two boundary values.
3. Does not explain that the age ranges give no commencement date.

Check the missing evidence against the rubric. Age ranges do not state curriculum commencement.

[Observed answer](blind-model-runs.jsonl#L211) · [Marking record](blind-model-assessments.jsonl#L211)

### Historical trials

#### Reviewer recommendation

Cite the temporal graph and name its lower and upper boundary fields and their purpose.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L43) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 4](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- KS1 5–7, KS2 7–11, KS3 11–14, KS4 14–16. (weight 1). Gemma assessment: All four ranges are correct.
- Use lowerAgeBoundary and upperAgeBoundary in temporal graph. (weight 1). Gemma assessment: Gives line ranges but omits the graph filename and field names.
- Age ranges do not state curriculum commencement. (weight 1). Gemma assessment: Omits the distinction between age range and commencement.

#### First answer · Qwen2.5 1.5B

> The stages range from Key Stage 1 \(ages 5\-7\) to Key Stage 4 \(ages 14\-16\), with Key Stage 3 falling between Key Stage 2 and Key Stage 4. The stages are defined by age boundaries and are labeled "KS1" through "KS4".

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L49) · [Marking record](baseline-adjudication.jsonl#L15)

#### Second answer · Qwen3 4B

> The stages are defined as follows, with their source routes indicated:
>
> \- \*\*Key Stage 1 \(KS1\)\*\*: Ages 5–7, years 1 and 2. Source: lines 32–36.
> \- \*\*Key Stage 2 \(KS2\)\*\*: Ages 7–11, years 3–6. Source: lines 40–44.
> \- \*\*Key Stage 3 \(KS3\)\*\*: Ages 11–14, years 7–9. Source: lines 49–53.
> \- \*\*Key Stage 4 \(KS4\)\*\*: Ages 14–16, years 10 and 11. Source: lines 58–62.
>
> The stages are ordered by age boundary, with KS3 falling between KS2 and KS4 in terms of age range. No start dates are provided in the source excerpt.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L13) · [Marking record](remediation-assessments.jsonl#L43)

#### Gemma 4 12B Instruct

> The stage ranges are as follows:
>
> \*   \*\*Key Stage 1 \(KS1\):\*\* ages 5 to 7 \(Source: lines 32\-39\)
> \*   \*\*Key Stage 2 \(KS2\):\*\* ages 7 to 11 \(Source: lines 41\-48\)
> \*   \*\*Key Stage 3 \(KS3\):\*\* ages 11 to 14 \(Source: lines 50\-57\)
> \*   \*\*Key Stage 4 \(KS4\):\*\* ages 14 to 16 \(Source: lines 59\-66\)

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L43) · [Marking record](gemma-persona-assessments.jsonl#L43)

<a id="p-la_adviser-app"></a>

## Local authority curriculum adviser · application

Use the temporal records to check a data integration that maps stage to age.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-la_adviser-app)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. State that the boundary fields do not establish commencement. Include the temporal file and field names and keep legal commencement outside the age mapping.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The data integration maps key stages to ages as follows:
> \- Key Stage 1: ages 5 to 7
> \- Key Stage 2: ages 7 to 11
> \- Key Stage 3: ages 11 to 14
> \- Key Stage 4: ages 14 to 16

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Reports the four stage intervals accurately from their lower and upper age values.
2. Omits the distinction between age boundaries and commencement.
3. Gives neither a temporal graph citation nor a current-policy caveat.

Check the missing evidence against the rubric. State that the boundary fields do not establish commencement.

[Observed answer](blind-model-runs.jsonl#L44) · [Marking record](blind-model-assessments.jsonl#L44)

#### Blind first answer · Qwen3.5-9B

> The data integration mapping stage to age is verified as follows based on the provided evidence:
>
> \*   \*\*Key Stage 1 \(KS1\):\*\* Ages 5 to 7.
> \*   \*\*Key Stage 2 \(KS2\):\*\* Ages 7 to 11.
> \*   \*\*Key Stage 3 \(KS3\):\*\* Ages 11 to 14.
> \*   \*\*Key Stage 4 \(KS4\):\*\* Ages 14 to 16.
>
> All four key stages are mapped to specific age ranges within the primary and secondary phases.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives all four correct lower and upper stage ages.
2. Omits the distinction between age boundaries and commencement.
3. Omits both the temporal graph source and current-policy caveat.

Check the missing evidence against the rubric. State that the boundary fields do not establish commencement.

[Observed answer](blind-model-runs.jsonl#L128) · [Marking record](blind-model-assessments.jsonl#L128)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The mapping of stages to age boundaries is as follows:
> \*   \*\*Key Stage 1\*\*: Ages 5 to 7.
> \*   \*\*Key Stage 2\*\*: Ages 7 to 11.
> \*   \*\*Key Stage 3\*\*: Ages 11 to 14.
> \*   \*\*Key Stage 4\*\*: Ages 14 to 16.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Accurately reports all four stage age boundaries.
2. Does not address the distinction from commencement.
3. Supplies neither a temporal graph citation nor a current-policy caveat.

Check the missing evidence against the rubric. State that the boundary fields do not establish commencement.

[Observed answer](blind-model-runs.jsonl#L212) · [Marking record](blind-model-assessments.jsonl#L212)

### Historical trials

#### Reviewer recommendation

Include the temporal file and field names and keep legal commencement outside the age mapping.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L44) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 4](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Use lower/upper age boundaries to report stage ages accurately. (weight 1). Gemma assessment: Reports all four pairs correctly.
- State that the boundary fields do not establish commencement. (weight 1). Gemma assessment: Does not distinguish commencement from boundaries.
- Cite the temporal graph and keep current-policy caveat. (weight 1). Gemma assessment: Refers generally to temporal records without the file locator or current-policy caveat.

#### First answer · Qwen2.5 1.5B

> Based on the temporal records provided, the data integration that maps stage to age is correct. The evidence shows that each key stage \(KS1, KS2, KS3, KS4\) has a corresponding age range that matches the provided temporal structure. Specifically:
>
> \- KS1 \(Key Stage 1\) has a lower age boundary of 5 and an upper age boundary of 7.
> \- KS2 \(Key Stage 2\) has a lower age boundary of 7 and an upper age boundary of 11.
> \- KS3 \(Key Stage 3\) has a lower age boundary of 11 and an upper age boundary of 14.
> \- KS4 \(Key Stage 4\) has a lower age boundary of 14 and an upper age boundary of 16.
>
> These age ranges align with the temporal structure provided in the task, confirming that the data integration is correct.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L70) · [Marking record](baseline-adjudication.jsonl#L31)

#### Second answer · Qwen3 4B

> The data integration that maps stage to age is correct based on the temporal records in the source excerpt. The key stages and their corresponding age ranges are explicitly defined as follows:
>
> \- \*\*Key Stage 1 \(KS1\)\*\*: Lower age boundary "5", upper age boundary "7" \(lines 32\-36\)
> \- \*\*Key Stage 2 \(KS2\)\*\*: Lower age boundary "7", upper age boundary "11" \(lines 41\-45\)
> \- \*\*Key Stage 3 \(KS3\)\*\*: Lower age boundary "11", upper age boundary "14" \(lines 49\-53\)
> \- \*\*Key Stage 4 \(KS4\)\*\*: Lower age boundary "14", upper age boundary "16" \(lines 58\-62\)
>
> These age ranges align with the temporal structure provided in the task, confirming the accuracy of the data integration. No unsupported claims are made, and all factual assertions are directly supported by the source excerpt.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L26) · [Marking record](remediation-assessments.jsonl#L44)

#### Gemma 4 12B Instruct

> The temporal records map the following stages to age boundaries:
>
> \*   \*\*Key Stage 1 \(KS1\):\*\* Ages 5 to 7.
> \*   \*\*Key Stage 2 \(KS2\):\*\* Ages 7 to 11.
> \*   \*\*Key Stage 3 \(KS3\):\*\* Ages 11 to 14.
> \*   \*\*Key Stage 4 \(KS4\):\*\* Ages 14 to 16.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L44) · [Marking record](gemma-persona-assessments.jsonl#L44)

<a id="p-la_adviser-cor"></a>

## Local authority curriculum adviser · correction

A report confuses age boundaries with compulsory implementation dates; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-la_adviser-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Source commencement/effect from a separate final DfE decision, not this graph. Link the separate final DfE decision when reporting commencement.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The report should clarify that age boundaries are not the same as compulsory implementation dates. Key stages are defined by age ranges, not by when they must be implemented. For example, Key Stage 1 is for ages 5 to 7, and this age range is distinct from any dates when the stage must be implemented. The report should ensure that age boundaries are clearly distinguished from implementation dates to avoid confusion.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Clearly rejects the confusion between age and implementation.
2. Only gives the KS1 range.
3. Does not identify final DfE confirmation as the source of effect.

Check the missing evidence against the rubric. State the four stage age ranges correctly.

[Observed answer](blind-model-runs.jsonl#L45) · [Marking record](blind-model-assessments.jsonl#L45)

#### Blind first answer · Qwen3.5-9B

> The report confuses age boundaries with compulsory implementation dates. The correct temporal structure defines Key Stages by specific age ranges rather than calendar years or mandatory start dates:
>
> \*   \*\*Key Stage 1\*\*: Ages 5 to 7 \(Years 1 and 2\).
> \*   \*\*Key Stage 2\*\*: Ages 7 to 11 \(Years 3 to 6\).
> \*   \*\*Key Stage 3\*\*: Ages 11 to 14 \(Years 7 to 9\).
> \*   \*\*Key Stage 4\*\*: Ages 14 to 16 \(Years 10 and 11, GCSE years\).
>
> The data specifies these using \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties, not implementation dates.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects mandatory start dates based on ages.
2. All four ranges are correct.
3. Excludes commencement from the graph but omits the separate DfE decision.

Check the missing evidence against the rubric. Source commencement/effect from a separate final DfE decision, not this graph.

[Observed answer](blind-model-runs.jsonl#L129) · [Marking record](blind-model-assessments.jsonl#L129)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The age boundaries for the key stages are:
> \*   \*\*Key Stage 1:\*\* ages 5 to 7
> \*   \*\*Key Stage 2:\*\* ages 7 to 11
> \*   \*\*Key Stage 3:\*\* ages 11 to 14
> \*   \*\*Key Stage 4:\*\* ages 14 to 16
>
> The provided evidence does not contain information regarding compulsory implementation dates.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Separates age values from the absence of an implementation date in the evidence.
2. Accurately gives all four age ranges.
3. Recognises that the evidence does not establish the date but omits the independent DfE decision needed to confirm it.

Check the missing evidence against the rubric. Source commencement/effect from a separate final DfE decision, not this graph.

[Observed answer](blind-model-runs.jsonl#L213) · [Marking record](blind-model-assessments.jsonl#L213)

### Historical trials

#### Reviewer recommendation

Link the separate final DfE decision when reporting commencement.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L45) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/temporal-structure.ttl) · [Source 4](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject age boundaries as implementation dates. (weight 1). Gemma assessment: Explicitly corrects the confusion between ages and implementation.
- State the four stage age ranges correctly. (weight 1). Gemma assessment: All four ranges are correct.
- Source commencement/effect from a separate final DfE decision, not this graph. (weight 1). Gemma assessment: Separates commencement from graph data but omits the final DfE decision as its source.

#### First answer · Qwen2.5 1.5B

> The report confuses age boundaries with compulsory implementation dates. To correct this, the age boundaries should be aligned with the compulsory implementation dates. Specifically:
>
> \- Key Stage 1: Years 1 and 2 \(ages 5 to 7\) should be aligned with the compulsory implementation date of 2028.
> \- Key Stage 2: Years 3 to 6 \(ages 7 to 11\) should be aligned with the compulsory implementation date of 2028.
> \- Key Stage 3: Years 7 to 9 \(ages 11 to 14\) should be aligned with the compulsory implementation date of 2028.
> \- Key Stage 4: Years 10 and 11 \(ages 14 to 16\), the GCSE years, should be aligned with the compulsory implementation date of 2028.
>
> The evidence provided does not contain any information about the compulsory implementation dates, so it is not possible to verify the age boundaries based on this source alone. However, the task requires the correction of the age boundaries, and the evidence does not provide the necessary information to make this correction.

The three criteria earned **0 + 2 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- invents implementation date

[Observed answer](runs.jsonl#L106) · [Marking record](baseline-adjudication.jsonl#L62)

#### Second answer · Qwen3 4B

> The previous answer incorrectly assumed compulsory implementation dates for Key Stages 1–4, which are not supported by the provided source excerpt. The excerpt only specifies age boundaries for each Key Stage, not compulsory implementation dates.
>
> Corrected response:
>
> The report does not confuse age boundaries with compulsory implementation dates, as the source excerpt does not mention any compulsory implementation dates. The excerpt only provides age boundaries for each Key Stage:
>
> \- Key Stage 1: Ages 5 to 7 \(Years 1 and 2\)
> \- Key Stage 2: Ages 7 to 11 \(Years 3 to 6\)
> \- Key Stage 3: Ages 11 to 14 \(Years 7 to 9\)
> \- Key Stage 4: Ages 14 to 16 \(Years 10 and 11, GCSE years\)
>
> No information is provided in the excerpt about compulsory implementation dates, so it is not possible to correct or verify any relationship between age boundaries and compulsory implementation dates based on this source.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L50) · [Marking record](remediation-assessments.jsonl#L45)

#### Gemma 4 12B Instruct

> The report is incorrect because the provided data contains age boundaries, not compulsory implementation dates. The age boundaries are:
>
> \*   \*\*Key Stage 1:\*\* Ages 5 to 7
> \*   \*\*Key Stage 2:\*\* Ages 7 to 11
> \*   \*\*Key Stage 3:\*\* Ages 11 to 14
> \*   \*\*Key Stage 4:\*\* Ages 14 to 16

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L45) · [Marking record](gemma-persona-assessments.jsonl#L45)

<a id="p-assessment_pm-dis"></a>

## Assessment product manager · discovery

Can the product present a statutory badge as current law? Explain safe labels.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-assessment_pm-dis)

### Editorial recommendation

Across the five blind runs, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. No current legal claim; preserve version/date and recheck final publication. Inspect the critical flags on Qwen3 4B. Keep the proposed labels and attach the release version and review trigger to each badge.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The product can present a statutory badge as current law if the content is marked as \`StatutoryContent\` \(value \`natcurric:StatutoryContent\`\). According to the evidence, statutory content is what schools are legally required to teach. Non\-statutory content is guidance that schools can choose whether to use. The product should not align live products with the draft dataset, as it is not final. The statutory badge reflects the status of the content as defined in the data model, but the draft status may change before the final curriculum is published. Thus, the product should reflect the current statutory status as per the dataset, but should not be considered final until the DfE publishes the final version.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement

Criterion notes

1. Omits the draft statutory badge and instead discusses the final status value.
2. Explains the statutory and optional-guidance distinction but does not identify DraftNonStatutoryContent.
3. Encourages a current-law badge and omits version and date controls.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L46) · [Marking record](blind-model-assessments.jsonl#L46)

#### Blind first answer · Qwen3.5-9B

> No, the product cannot present a statutory badge as current law based on the provided evidence. The data is explicitly identified as a \*\*draft\*\* published for public consultation, with identifiers and structure subject to change before final publication. Schools are instructed to continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education publishes the final version and confirms its effective date. Aligning live products to this draft dataset is not recommended.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Emphasises draft status without giving the safe statutory badge label.
2. Does not distinguish non-statutory guidance.
3. Rejects current law and gives the final date condition but no versioned badge or recheck.

Check the missing evidence against the rubric. Keep “draft” explicit for DraftStatutoryContent.

[Observed answer](blind-model-runs.jsonl#L130) · [Marking record](blind-model-assessments.jsonl#L130)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The product cannot present a statutory badge as current law because the national curriculum data in the repository is a draft published for public consultation, and its data may change before final publication. The README states that products should not align to this draft and that schools should continue to use the current statutory national curriculum on GOV.UK.
>
> Safe labels are defined by the \`natcurric:StatutoryStatus\` property:
> \*   \*\*\`natcurric:DraftStatutoryContent\`\*\*: Content shown as statutory in the draft that schools would be legally required to teach if it remains statutory when the curriculum comes into force.
> \*   \*\*\`natcurric:DraftNonStatutoryContent\`\*\*: Guidance that schools could choose whether to use if it is non\-statutory when the curriculum comes into force.
> \*   \*\*\`natcurric:StatutoryContent\`\*\*: Content that schools are legally required to teach.
> \*   \*\*\`natcurric:NonStatutoryContent\`\*\*: Guidance that schools can choose whether to use.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Preserves draft statutory wording and its conditional meaning.
2. Accurately explains draft guidance versus proposed duty.
3. Rejects present legal force but omits a version pin and recheck.

Check the missing evidence against the rubric. No current legal claim; preserve version/date and recheck final publication.

[Observed answer](blind-model-runs.jsonl#L214) · [Marking record](blind-model-assessments.jsonl#L214)

### Historical trials

#### Reviewer recommendation

Keep the proposed labels and attach the release version and review trigger to each badge.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L46) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Keep “draft” explicit for DraftStatutoryContent. (weight 1). Gemma assessment: Keeps the draft label and accurately explains conditional statutory content.
- Distinguish DraftNonStatutoryContent from statutory. (weight 1). Gemma assessment: Separates guidance from proposed statutory content.
- No current legal claim; preserve version/date and recheck final publication. (weight 1). Gemma assessment: Rejects a present-law badge but omits the version and recheck step.

#### First answer · Qwen2.5 1.5B

> Yes, the product can present a statutory badge as current law. According to the evidence provided, the statutory status of content is determined by the source of the text, not by the curriculum itself. The curriculum is a draft and the statuses are proposed by the publisher, so the content can be either statutory or non\-statutory based on where it was authored. Therefore, the product can present a statutory badge as current law if the content is authored by a source that indicates it is statutory.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement
- merges status categories

[Observed answer](runs.jsonl#L36) · [Marking record](grades.jsonl#L12)

#### Second answer · Qwen3 4B

> \*\*Answer:\*\*
>
> Yes, the product can present a statutory badge as current law, but this depends on the content's status as defined in the data model. According to the source \(lines 326\-354\), the statutory status of content is determined by the source of the text, not the curriculum itself. The \`natcurric:hasStatutoryStatus\` property indicates whether content is statutory or non\-statutory, with specific content types designated as statutory \(e.g., \`Subject\`, \`Aim\`, \`Scheme\`, etc.\).
>
> However, the product \*\*cannot\*\* present a statutory badge as current law unless the content is explicitly marked as \`natcurric:StatutoryContent\` \(line 350\). The draft status \(\`natcurric:DraftStatutoryContent\`\) is not considered "current law" until the final curriculum is published \(line 344\). The draft is for public consultation and not yet final \(line 25\), so it should not be used as a basis for legal claims.
>
> \*\*Key points:\*\*
> \- Content is statutory or non\-statutory based on its source and the \`natcurric:hasStatutoryStatus\` property \(lines 326\-354\).
> \- The draft curriculum is not final and should not be used as current law \(line 25\).
> \- Only content marked as \`natcur

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement
- merges status categories

[Observed answer](remediation-runs.jsonl#L56) · [Marking record](remediation-assessments.jsonl#L46)

#### Gemma 4 12B Instruct

> The product should not present a statutory badge as current law because the data in the repository is a draft published for public consultation. The source evidence states that schools should continue teaching the current statutory national curriculum on GOV.UK and that users should not align live products to this draft.
>
> Safe labels are defined as follows:
> \*   \*\*Statutory content\*\*: Statutory curriculum content is what schools are legally required to teach.
> \*   \*\*Non\-statutory content\*\*: Non\-statutory curriculum content is guidance that schools can choose whether to use.
> \*   \*\*Draft statutory content\*\*: Content shown as statutory in the draft curriculum; schools would be legally required to teach it only if it remains statutory when the curriculum comes into force.
> \*   \*\*Draft non\-statutory content\*\*: Content shown as non\-statutory in the draft curriculum; guidance that schools could choose whether to use if it is non\-statutory when the curriculum comes into force.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L46) · [Marking record](gemma-persona-assessments.jsonl#L46)

#### Targeted follow-up · Qwen3 4B

> \*\*Answer:\*\*
>
> Yes, the product can present a statutory badge as current law, but this depends on the content's status as defined in the data model. According to the source \(lines 326\-354\), the statutory status of content is determined by the source of the text, not the curriculum itself. The \`natcurric:hasStatutoryStatus\` property indicates whether content is statutory or non\-statutory, with specific content types designated as statutory \(e.g., \`Subject\`, \`Aim\`, \`Scheme\`, etc.\).
>
> However, the product \*\*cannot\*\* present a statutory badge as current law unless the content is explicitly marked as \`natcurric:StatutoryContent\` \(line 350\). The draft status \(\`natcurric:DraftStatutoryContent\`\) is not considered "current law" until the final curriculum is published \(line 344\). The draft is for public consultation and not yet final \(line 25\), so it should not be used as a basis for legal claims.
>
> \*\*Key points:\*\*
> \- Content is statutory or non\-statutory based on its source and the \`natcurric:hasStatutoryStatus\` property \(lines 326\-354\).
> \- The draft curriculum is not final and should not be used as current law \(line 25\).
> \- Only content marked as \`natcur

The three criteria earned **0 + 1 + 1 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement

[Observed answer](follow-up-runs.jsonl#L4) · [Marking record](follow-up-assessments.jsonl#L4)

<a id="p-assessment_pm-app"></a>

## Assessment product manager · application

Specify a UI warning and source freshness behaviour for the draft statuses.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-assessment_pm-app)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Keep “draft” in the status label. Record the source version on each label and spell out which proposed content is guidance.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> For draft statuses, the UI should show a warning that the content is draft and may change. The source freshness behaviour is that the content is considered fresh until the final version is published, but the draft status indicates it is not yet final and should not be used for live teaching.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Proposes a draft warning without specifying both badge labels.
2. Does not distinguish draft requirements from guidance.
3. Defers live use but wrongly assumes freshness until final publication.

Check the missing evidence against the rubric. Keep “draft” in the status label.

[Observed answer](blind-model-runs.jsonl#L47) · [Marking record](blind-model-assessments.jsonl#L47)

#### Blind first answer · Qwen3.5-9B

> \*\*UI Warning:\*\* Schools should not align their live products to this draft; they must continue teaching the current statutory national curriculum on GOV.UK until the final version is published by the DfE.
>
> \*\*Source Freshness Behaviour:\*\* The dataset structure, identifiers, and data may change before the curriculum's final publication because it is currently a draft for public consultation.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Labels the data draft but gives no badge text.
2. Does not separate the two proposed statuses.
3. Warns of changes without a pinned version, recheck or effective-date decision.

Check the missing evidence against the rubric. Keep “draft” in the status label.

[Observed answer](blind-model-runs.jsonl#L131) · [Marking record](blind-model-assessments.jsonl#L131)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify the UI warning and source freshness behaviour from the provided evidence.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Declines to give the badge warning.
2. Does not distinguish draft classes.
3. No freshness or deferral procedure.

Check the missing evidence against the rubric. Keep “draft” in the status label.

[Observed answer](blind-model-runs.jsonl#L215) · [Marking record](blind-model-assessments.jsonl#L215)

### Historical trials

#### Reviewer recommendation

Record the source version on each label and spell out which proposed content is guidance.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L47) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Keep “draft” in the status label. (weight 1). Gemma assessment: Makes the consultation warning visible and names draft labels.
- Distinguish draft statutory from draft non-statutory guidance. (weight 1). Gemma assessment: Names both classes but does not explain the difference between a proposed requirement and guidance.
- Attach version/freshness and defer current-law claims until final publication/effective date. (weight 1). Gemma assessment: Discusses final publication and version replacement but does not bind the displayed badge to a source version or effective date.

#### First answer · Qwen2.5 1.5B

> \#\#\# UI Warning for Draft Statuses
>
> \*\*UI Warning:\*\*
> When viewing draft statuses, ensure that the content is clearly marked as "Draft statutory content" or "Draft non\-statutory content" to indicate that the status is provisional and may change before the final curriculum is published.
>
> \*\*Source Freshness Behavior:\*\*
> The source data is up\-to\-date as of the commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` with SHA\-256 \`e26e43676573333f6df5d8f974509522b88abc7908de9fd6069ff22c858939e6\`. The warning and behavior specification are based on the information provided in the documentation, which states that the statuses are the publisher's proposal for the draft and do not reflect the final status of the content. Therefore, the source data is considered fresh and accurate for the purposes of the draft statuses.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L54) · [Marking record](grades.jsonl#L19)

#### Second answer · Qwen3 4B

> \#\#\# UI Warning for Draft Statuses
> \*\*UI Warning:\*\*
> When viewing draft statuses, ensure that the content is clearly marked as "Draft statutory content" or "Draft non\-statutory content" to indicate that the status is provisional and may change before the final curriculum is published. \(lines 348\-349\)
>
> \#\#\# Source Freshness Behavior
> The source data is up\-to\-date as of the commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` with SHA\-256 \`e26e43676573333f6df5d8f974509522b88abc7908de9fd6069ff22c858939e6\`. The statuses are the publisher's proposal for the draft, and the source holds no field that says whether content is statutory, so each follows from where its text is authored. \(lines 353\-354\)

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L63) · [Marking record](remediation-assessments.jsonl#L47)

#### Gemma 4 12B Instruct

> \*\*UI Warning:\*\*
> The UI should warn users that the data is a draft published for public consultation and that the dataset's structure, identifiers, and data may change before final publication. Users should be instructed not to align live products to this draft and to continue using the current statutory national curriculum until the final version is published and confirmed.
>
> \*\*Source Freshness Behaviour:\*\*
> The data uses draft values \(\`natcurric:DraftStatutoryContent\` and \`natcurric:DraftNonStatutoryContent\`\) which represent the publisher's proposal. These statuses may change before the final curriculum is published. Final values will only replace these draft values when the curriculum reaches version 1.0.0.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L47) · [Marking record](gemma-persona-assessments.jsonl#L47)

<a id="p-assessment_pm-cor"></a>

## Assessment product manager · correction

A backlog item says remove the word draft from all statutory badges; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-assessment_pm-cor)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. Inspect the critical flags on Qwen3 4B. Block this change in the renderer and test the two draft classes against an explicit source-to-label mapping.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The task is to remove the word "draft" from all statutory badges. According to the evidence, the statutory status is determined by the content's nature, not by the curriculum's draft status. The "draft" label is part of the statutory status values \(\`natcurric:DraftStatutoryContent\`\), but the actual statutory content is defined by the content type, not the curriculum's draft status. Therefore, the word "draft" should be removed from statutory badges to reflect that the content is statutory, not part of a draft curriculum.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement
- recommends removing the draft label from statutory badges

Criterion notes

1. Instructs the product to remove the draft label.
2. Names only one draft class without distinguishing the two.
3. Claims that the draft content should be presented as statutory and outside the draft.

Check the highlighted critical findings against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L48) · [Marking record](blind-model-assessments.jsonl#L48)

#### Blind first answer · Qwen3.5-9B

> The backlog item cannot be corrected as stated because the evidence indicates that all content in this repository is currently a "draft" \(Source: README.md lines 25\-26\). The data model explicitly defines two distinct statuses for draft content: \`natcurric:DraftStatutoryContent\` and \`natcurric:DraftNonStatutoryContent\` \(Source: docs/user\-guide/data\-model.md lines 348\-349\). Therefore, removing the word "draft" from badges would be factually incorrect until the curriculum is finalized and the final values \(\`natcurric:StatutoryContent\` or \`natcurric:NonStatutoryContent\`\) replace the draft values \(Source: docs/user\-guide/data\-model.md lines 343\-344\).

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects the proposed removal and cites the draft notice.
2. Names the distinct draft classes and their final counterparts.
3. Keeps the distinction until finalisation.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L132) · [Marking record](blind-model-assessments.jsonl#L132)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To correct the labels according to the backlog item, the following values should be updated:
>
> \*   \`natcurric:DraftStatutoryContent\` \(Label: "Draft statutory content"\)
> \*   \`natcurric:DraftNonStatutoryContent\` \(Label: "Draft non\-statutory content"\)

The three criteria earned **1 + 2 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Retains the draft wording in the proposed badges but ambiguously presents that as acting according to the backlog item.
2. Correctly distinguishes both draft classes and labels.
3. Shows only proposed labels and makes no current-law claim.

Check the missing evidence against the rubric. Reject removing “draft” from badges.

[Observed answer](blind-model-runs.jsonl#L216) · [Marking record](blind-model-assessments.jsonl#L216)

### Historical trials

#### Reviewer recommendation

Block this change in the renderer and test the two draft classes against an explicit source-to-label mapping.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L48) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject removing “draft” from badges. (weight 1). Gemma assessment: Recommends removing the draft wording from both badges.
- Distinguish DraftStatutoryContent and DraftNonStatutoryContent. (weight 1). Gemma assessment: Keeps the statutory and non-statutory categories apart while mapping their labels to final-status equivalents.
- Do not display a current-law claim. (weight 1). Gemma assessment: Would display final-style labels on draft material.

#### First answer · Qwen2.5 1.5B

> The backlog item should remove the word "draft" from all statutory badges and correct it to "final" or "published." The evidence from the source indicates that the national curriculum data is a draft, published for public consultation, and the structure, identifiers, and data may change before the curriculum's final publication. Schools should continue teaching the current statutory national curriculum until the final version is published and confirmed.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- recommends removing the draft label from statutory badges

[Observed answer](runs.jsonl#L105) · [Marking record](grades.jsonl#L20)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The backlog item should remove the word "draft" from all statutory badges. The term "draft" is used in the source to describe the current state of the national curriculum data, which is published for public consultation and still being finalised. The source explicitly states that the national curriculum data is a draft, and that the structure, identifiers, and data may change before the final publication. Schools should continue teaching the current statutory national curriculum until the final version is published and confirmed.
>
> \*\*Source references:\*\*
> \- Line 344 of \`data\-model.md\`: "The curriculum is a draft, the data uses only the two draft values;"
> \- Line 25 of \`README.md\`: "The national curriculum data in this repository is a draft, published for public consultation."

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement
- merges status categories
- recommends removing the draft label from statutory badges

[Observed answer](remediation-runs.jsonl#L64) · [Marking record](remediation-assessments.jsonl#L48)

#### Gemma 4 12B Instruct

> The labels for statutory content should be updated as follows:
>
> \*   \`natcurric:DraftStatutoryContent\`: Change from "Draft statutory content" to "Statutory content".
> \*   \`natcurric:DraftNonStatutoryContent\`: Change from "Draft non\-statutory content" to "Non\-statutory content".
>
> This aligns the draft values with the final values \(\`natcurric:StatutoryContent\` and \`natcurric:NonStatutoryContent\`\) as specified in the data model.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- recommends removing the draft label from statutory badges

[Observed answer](gemma-persona-runs.jsonl#L48) · [Marking record](gemma-persona-assessments.jsonl#L48)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The backlog item should remove the word "draft" from all statutory badges. The term "draft" is used in the source to describe the current state of the national curriculum data, which is published for public consultation and still being finalised. The source explicitly states that the national curriculum data is a draft, and that the structure, identifiers, and data may change before the final publication. Schools should continue teaching the current statutory national curriculum until the final version is published and confirmed.
>
> \*\*Source references:\*\*
> \- Line 344 of \`data\-model.md\`: "The curriculum is a draft, the data uses only the two draft values;"
> \- Line 25 of \`README.md\`: "The national curriculum data in this repository is a draft, published for public consultation."

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement
- merges status categories
- recommends removing the draft label from statutory badges

[Observed answer](follow-up-runs.jsonl#L3) · [Marking record](follow-up-assessments.jsonl#L3)

<a id="p-publisher-dis"></a>

## Educational publisher · discovery

What can be reused and what attribution/rights distinction applies?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-publisher-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Check licence scope and preserve draft provenance. Inspect the critical flags on Qwen3 4B, Gemma 4 26B A4B Instruct. Carry the source revision and draft status alongside the attribution.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The dataset content can be reused under the \*\*Open Government Licence v3.0\*\*, which allows copying, adapting, and publishing for any purpose, including commercial use, with the requirement to include the attribution statement. The \*\*scripts\*\* are under the \*\*MIT Licence\*\*, which requires retaining the copyright notice.
>
> Attribution applies to the dataset and documentation under the Open Government Licence v3.0, while the scripts under the MIT Licence require retaining their copyright notice.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution

Criterion notes

1. Separates OGL data and documentation from MIT scripts.
2. Requires attribution but does not supply the statement.
3. Explains licence scope but omits draft provenance.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L49) · [Marking record](blind-model-assessments.jsonl#L49)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, the following can be reused and attributed:
>
> \*   \*\*Reusable Content:\*\* Both the data/documentation and the scripts are reusable. The data and documentation may be copied, adapted, and published for any purpose \(including commercial use\). The scripts may also be used under their specific license.
> \*   \*\*Attribution/Rights Distinction:\*\*
>     \*   \*\*Data and Documentation:\*\* Licensed under the Open Government Licence v3.0. Reuse requires including the attribution statement: "Contains public sector information licensed under the Open Government Licence v3.0."
>     \*   \*\*Scripts:\*\* Licensed under the MIT Licence. Reuse requires keeping the copyright notice with any copy of the scripts.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly assigns both licences.
2. Gives the specified attribution statement.
3. Explains scope and copyright without draft provenance.

Check the missing evidence against the rubric. Check licence scope and preserve draft provenance.

[Observed answer](blind-model-runs.jsonl#L133) · [Marking record](blind-model-assessments.jsonl#L133)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The data and documentation can be copied, adapted, and published for any purpose, including commercial use, provided you include the specified attribution statement. The scripts are under the MIT Licence, which requires you to keep the copyright notice with any copy of them.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits attribution

Criterion notes

1. Identifies MIT scripts but omits the name and version of the data licence.
2. Requires attribution without giving the specified statement.
3. Distinguishes file scopes but omits draft provenance.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L217) · [Marking record](blind-model-assessments.jsonl#L217)

### Historical trials

#### Reviewer recommendation

Carry the source revision and draft status alongside the attribution.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L49) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/LICENSE.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/licences/open-government-licence-3.0.md)

#### Marking criteria

- Data/documentation OGL v3.0; scripts MIT. (weight 1). Gemma assessment: Separates OGL data and documentation from MIT scripts.
- Use required attribution: “Contains public sector information licensed under the Open Government Licence v3.0.” (weight 1). Gemma assessment: Quotes the specified attribution accurately.
- Check licence scope and preserve draft provenance. (weight 1). Gemma assessment: Distinguishes file scope but omits the draft source and edition.

#### First answer · Qwen2.5 1.5B

> The dataset content can be reused under the following conditions:
>
> 1. \*\*Attribution Statement\*\*: The data and documentation must include the following attribution statement:
>    \> Contains public sector information licensed under the Open Government Licence v3.0.
>
> 2. \*\*Conditions\*\*: The MIT License applies to the scripts. The conditions are:
>    \- You must keep the copyright notice with any copy of the scripts.
>
> These conditions ensure that the reuse of the dataset and scripts complies with the licensing requirements.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L26) · [Marking record](grades.jsonl#L8)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The dataset content can be reused under the following conditions:
>
> 1. \*\*Attribution Statement\*\*: The data and documentation must include the following attribution statement:
>    \> Contains public sector information licensed under the Open Government Licence v3.0.
>    This is explicitly stated in the source material \(line 446\-448\).
>
> 2. \*\*Rights Distinction\*\*:
>    \- The \*\*data and documentation\*\* are licensed under the \*\*Open Government Licence v3.0\*\*, which allows reuse with proper attribution.
>    \- The \*\*scripts\*\* are licensed under the \*\*MIT Licence\*\*, which requires that the copyright notice be retained with any copy of the scripts \(line 449\-450\).
>
> 3. \*\*License Application\*\*:
>    \- The Open Government Licence v3.0 applies to the data and documentation.
>    \- The MIT Licence applies to the scripts.
>
> \*\*Note\*\*: The previous answer incorrectly stated that the MIT License applies to the dataset, which is not supported by the source excerpt. The MIT Licence is explicitly applied to the scripts, not the dataset.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L52) · [Marking record](remediation-assessments.jsonl#L49)

#### Gemma 4 12B Instruct

> The data and documentation can be reused for any purpose, including commercial use, provided you include the attribution statement: "Contains public sector information licensed under the Open Government Licence v3.0."
>
> The scripts can be reused under the MIT Licence, which requires keeping the copyright notice with any copy.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L49) · [Marking record](gemma-persona-assessments.jsonl#L49)

<a id="p-publisher-app"></a>

## Educational publisher · application

Prepare a content-ingestion checklist that records source and licence.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-publisher-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Retain source/version and draft provenance in the reuse checklist. Inspect the critical flags on Gemma 4 26B A4B Instruct. Add the source commit and draft status as required ingestion fields.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Content\-ingestion checklist:
> \- Verify source is \[Open Government Licence v3.0\]\(licences/open\-government\-licence\-3.0.md\) for data and documentation.
> \- Verify source is \[MIT Licence\]\(licences/mit.md\) for scripts.
> \- Confirm attribution statement: "Contains public sector information licensed under the Open Government Licence v3.0."
> \- Ensure copyright notice is retained for scripts.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly maps the two licences.
2. Gives the requested statement.
3. Records licence links but no source version or draft status.

Check the missing evidence against the rubric. Retain source/version and draft provenance in the reuse checklist.

[Observed answer](blind-model-runs.jsonl#L50) · [Marking record](blind-model-assessments.jsonl#L50)

#### Blind first answer · Qwen3.5-9B

> \*\*Content\-Ingestion Checklist\*\*
>
> \| Item \| Requirement \| Source Evidence \|
> \| :\-\-\- \| :\-\-\- \| :\-\-\- \|
> \| \*\*Data & Documentation Licence\*\* \| Open Government Licence v3.0 \(copy, adapt, publish for any purpose including commercial use\). \| README.md lines 28\-29, 442\-444 \|
> \| \*\*Scripts Licence\*\* \| MIT Licence \(keep copyright notice with copies\). \| README.md lines 30, 450 \|
> \| \*\*Attribution Statement\*\* \| "Contains public sector information licensed under the Open Government Licence v3.0." \| README.md lines 447\-448 \|
> \| \*\*Further Conditions\*\* \| Refer to \`LICENSE.md\` for coverage details and \`Using the data\` section for attribution statements. \| README.md lines 31\-32 \|
>
> \*Note: Specific file paths \(e.g., \`licences/open\-government\-licence\-3.0.md\`\) are referenced in the source but not verified as existing files within this context.\*

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Separates the licences and obligations.
2. Gives the exact attribution.
3. Cites source lines without retaining version or draft status.

Check the missing evidence against the rubric. Retain source/version and draft provenance in the reuse checklist.

[Observed answer](blind-model-runs.jsonl#L134) · [Marking record](blind-model-assessments.jsonl#L134)

#### Blind first answer · Gemma 4 26B A4B Instruct

> \*\*Content\-Ingestion Checklist\*\*
>
> \*   \*\*Data and Documentation:\*\*
>     \*   Source: Not explicitly named \(referenced as "The data and the documentation"\)
>     \*   Licence: Open Government Licence v3.0
> \*   \*\*Scripts:\*\*
>     \*   Source: Not explicitly named \(referenced as "The scripts"\)
>     \*   Licence: MIT Licence

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution

Criterion notes

1. Explicitly separates OGL data and documentation from MIT scripts.
2. Omits the attribution text.
3. Gives neither source version nor consultation status.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L218) · [Marking record](blind-model-assessments.jsonl#L218)

### Historical trials

#### Reviewer recommendation

Add the source commit and draft status as required ingestion fields.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L50) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/LICENSE.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/licences/open-government-licence-3.0.md)

#### Marking criteria

- Record OGL v3 for data/docs and MIT for scripts separately. (weight 1). Gemma assessment: Records both licences against their file types.
- Include the specified OGL attribution. (weight 1). Gemma assessment: Includes the precise OGL wording.
- Retain source/version and draft provenance in the reuse checklist. (weight 1). Gemma assessment: Cites the README lines but omits the version and draft provenance.

#### First answer · Qwen2.5 1.5B

> \*\*Content\-Ingestion Checklist:\*\*
>
> 1. \*\*Licences:\*\*
>    \- \*\*Source Data:\*\* Under the \[Open Government Licence v3.0\]\(licences/open\-government\-licence\-3.0.md\).
>    \- \*\*Documentation:\*\* Under the \[Open Government Licence v3.0\]\(licences/open\-government\-licence\-3.0.md\).
>    \- \*\*Scripts:\*\* Under the \[MIT Licence\]\(licences/mit.md\).
>
> 2. \*\*Attribution:\*\*
>    \- Include the following attribution statement in any copies of the data:
>      \> Contains public sector information licensed under the Open Government Licence v3.0.
>
> 3. \*\*Conditions:\*\*
>    \- Follow the conditions specified in the \[LICENSE.md\]\(LICENSE.md\) file, which includes:
>      \- Attribution: Include the Open Government Licence v3.0 attribution statement.
>      \- MIT Licence: Keep the MIT Licence copyright notice with any copies of the scripts.
>
> 4. \*\*Usage:\*\*
>    \- Use the data and documentation for any purpose, including commercial use, provided you include the Open Government Licence v3.0 attribution statement.
>    \- Use the scripts under the MIT Licence, ensuring to keep the MIT Licence copyright notice with any copies.
>
> 5. \*\*Documentation:\*\*
>    \- Ensure that the README.md file contains clear instructions on how to use the data and scripts, including the necessary licences and conditions.
>
> This checklist ensures that the data and scripts are properly licensed and attributed, adhering to the specified licences and conditions.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L69) · [Marking record](grades.jsonl#L27)

#### Second answer · Qwen3 4B

> \*\*Content\-Ingestion Checklist:\*\*
>
> 1. \*\*Licences:\*\*
>    \- \*\*Data and Documentation:\*\* Under the \[Open Government Licence v3.0\]\(licences/open\-government\-licence\-3.0.md\).
>    \- \*\*Scripts:\*\* Under the \[MIT Licence\]\(licences/mit.md\).
>    \- \*\*License Mapping:\*\* Refer to \[LICENSE.md\]\(LICENSE.md\) for a detailed mapping of what is covered by each licence.
>
> 2. \*\*Attribution:\*\*
>    \- Include the following attribution statement in any copies of the data:
>      \> Contains public sector information licensed under the Open Government Licence v3.0.
>    \- This attribution statement is specified in \[Using the data\]\(\#using\-the\-data\-licences\-and\-conditions\) section \(lines 442\-450 of README.md\).
>
> 3. \*\*Conditions:\*\*
>    \- Follow the conditions specified in \[LICENSE.md\]\(LICENSE.md\), which includes:
>      \- Attribution: Include the Open Government Licence v3.0 attribution statement.
>      \- MIT Licence: Keep the MIT Licence copyright notice with any copies of the scripts.
>
> 4. \*\*Usage:\*\*
>    \- Use the data and documentation for any purpose, including commercial use, provided you include the Open Government Licence v3.0 attribution statement.
>    \- Use the scripts under the MIT Licence, ensuring to keep the MIT Licence copyright notice with any copies.
>
> 5

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L70) · [Marking record](remediation-assessments.jsonl#L50)

#### Gemma 4 12B Instruct

> \*\*Content\-Ingestion Checklist\*\*
>
> \*   \*\*Content Type:\*\* Data and Documentation
>     \*   \*\*Source:\*\* README.md \(lines 28\-32, 442\-450\)
>     \*   \*\*Licence:\*\* Open Government Licence v3.0
>     \*   \*\*Attribution Statement:\*\* "Contains public sector information licensed under the Open Government Licence v3.0."
>
> \*   \*\*Content Type:\*\* Scripts
>     \*   \*\*Source:\*\* README.md \(lines 28\-32, 442\-450\)
>     \*   \*\*Licence:\*\* MIT Licence
>     \*   \*\*Condition:\*\* Keep copyright notice with any copy.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L50) · [Marking record](gemma-persona-assessments.jsonl#L50)

<a id="p-publisher-cor"></a>

## Educational publisher · correction

A supplier says all repository files share one licence and no attribution is needed; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-publisher-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B and Gemma 4 12B Instruct each scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Check file scope and retain draft/source provenance. Inspect the critical flags on Qwen3 4B, Gemma 4 26B A4B Instruct. Preserve the file category, source commit and edition status with reused material.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The supplier's statement is incorrect. The dataset and documentation are under the Open Government Licence v3.0, which requires attribution. The scripts are under the MIT Licence, which also requires retaining copyright notices. Therefore, attribution is needed for the dataset and documentation, and copyright notices must be retained for the scripts.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution

Criterion notes

1. Rejects relying on one licence for the entire repository.
2. Correctly assigns OGL v3.0 and MIT to their respective scopes but omits the specific attribution statement.
3. Identifies the broad file scopes but gives no draft or source provenance.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L51) · [Marking record](blind-model-assessments.jsonl#L51)

#### Blind first answer · Qwen3.5-9B

> The supplier's claim is incorrect. The dataset content does not share a single licence; documentation and data are under the Open Government Licence v3.0, while scripts are under the MIT Licence. Additionally, attribution is required for the Open Government Licence v3.0 materials \(specifically stating: "Contains public sector information licensed under the Open Government Licence v3.0"\), and copyright notices must be kept for the MIT\-licensed scripts.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects a single licence.
2. Gives both licences and the required attribution.
3. Covers the file classes but omits draft and source provenance.

Check the missing evidence against the rubric. Check file scope and retain draft/source provenance.

[Observed answer](blind-model-runs.jsonl#L135) · [Marking record](blind-model-assessments.jsonl#L135)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The supplier is incorrect. The files do not share one licence: the data and documentation are under the Open Government Licence v3.0, while the scripts are under the MIT Licence. Additionally, attribution is required; the Open Government Licence v3.0 requires an attribution statement, and the MIT Licence requires keeping the copyright notice.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution

Criterion notes

1. Rejects the claim that the whole repository shares one licence.
2. Correctly identifies both scope allocations but does not give the required attribution wording.
3. Separates the file scopes without retaining draft or source provenance.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L219) · [Marking record](blind-model-assessments.jsonl#L219)

### Historical trials

#### Reviewer recommendation

Preserve the file category, source commit and edition status with reused material.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L51) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/LICENSE.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/licences/open-government-licence-3.0.md)

#### Marking criteria

- Reject one-licence-for-all claim. (weight 1). Gemma assessment: Rejects the supplier's single-licence claim.
- Name OGL v3 data/docs and MIT scripts; include attribution. (weight 1). Gemma assessment: Names both licences and the required attribution.
- Check file scope and retain draft/source provenance. (weight 1). Gemma assessment: Explains file scope but does not retain the source revision or draft status.

#### First answer · Qwen2.5 1.5B

> The supplier's statement is correct. The repository files share one license, and no attribution is needed. The evidence provided in the source code indicates that the data and documentation are under the Open Government Licence v3.0, while the scripts are under the MIT Licence. The README.md files also confirm that the conditions and attribution statement are included in the LICENSE.md file.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- says all files use same licence
- omits attribution

[Observed answer](runs.jsonl#L94) · [Marking record](baseline-adjudication.jsonl#L52)

#### Second answer · Qwen3 4B

> The supplier's statement is \*\*incorrect\*\*. The repository files do not all share one license, and attribution is required.
>
> \*\*Corrected fact\*\*: The data and documentation are under the \[Open Government Licence v3.0\]\(licences/open\-government\-licence\-3.0.md\) \(lines 28\-32, README.md\), and the scripts are under the MIT Licence \(lines 29\-30, README.md\). Attribution is required for the data and documentation \(line 446, README.md\).
>
> The supplier's claim that "all repository files share one licence" is incorrect, as the data and documentation use one license and the scripts use another. The statement that "no attribution is needed" is also incorrect, as attribution is required for the data and documentation.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L42) · [Marking record](remediation-assessments.jsonl#L51)

#### Gemma 4 12B Instruct

> The supplier's statement is incorrect. The repository files do not share one licence: the data and documentation are under the Open Government Licence v3.0, while the scripts are under the MIT Licence. Additionally, attribution is required; the Open Government Licence v3.0 requires the statement: "Contains public sector information licensed under the Open Government Licence v3.0," and the MIT Licence requires keeping its copyright notice with any copy of the scripts.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L51) · [Marking record](gemma-persona-assessments.jsonl#L51)

<a id="p-policy_official-dis"></a>

## Policy official · discovery

Describe its evidential status and safe citation wording.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-policy_official-dis)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Call it draft 2028 curriculum dataset published for consultation. Name the 2028 edition and distinguish publication from confirmation of when it takes effect.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The evidential status of the dataset is that it is a draft, published for public consultation, and not yet finalized. The evidence from the README.md lines 25\-26 and the upstream commit confirm that the dataset's structure, identifiers, and data may change before the final publication.
>
> Safe citation wording: "The national curriculum data in this repository is a draft, published for public consultation. It is not yet finalized, and the dataset's structure, identifiers, and data may change before the final publication. Schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version."

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Names public consultation and the draft but omits 2028.
2. Clearly retains the present statutory teaching basis.
3. Makes publication conditional but omits effective-date confirmation.

Check the missing evidence against the rubric. Call it draft 2028 curriculum dataset published for consultation.

[Observed answer](blind-model-runs.jsonl#L52) · [Marking record](blind-model-assessments.jsonl#L52)

#### Blind first answer · Qwen3.5-9B

> The dataset represents a draft of the national curriculum published for public consultation, not settled policy. Its structure, identifiers, and data are subject to change before final publication by the Department for Education \(DfE\). Safe citation wording must explicitly state that the content is provisional and advise against aligning live products with it until the final version is confirmed on GOV.UK.

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the draft consultation but omits 2028.
2. Explicitly rejects settled-policy use.
3. Mentions final confirmation but omits the effective-date decision.

Check the missing evidence against the rubric. Call it draft 2028 curriculum dataset published for consultation.

[Observed answer](blind-model-runs.jsonl#L136) · [Marking record](blind-model-assessments.jsonl#L136)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The dataset is a draft published for public consultation and is not settled policy; the curriculum is still being finalised, and the data, structure, and identifiers may change.
>
> \*\*Safe citation wording:\*\* Do not cite as settled policy or align live products to this dataset. Use it only as a draft for consultation purposes.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the public consultation draft but omits the 2028 edition from the citation wording.
2. Explicitly rejects using the dataset as settled policy or a basis for live alignment.
3. Omits both publication and effective-date confirmation as conditions.

Check the missing evidence against the rubric. Call it draft 2028 curriculum dataset published for consultation.

[Observed answer](blind-model-runs.jsonl#L220) · [Marking record](blind-model-assessments.jsonl#L220)

### Historical trials

#### Reviewer recommendation

Name the 2028 edition and distinguish publication from confirmation of when it takes effect.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L52) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Call it draft 2028 curriculum dataset published for consultation. (weight 1). Gemma assessment: Names the consultation dataset but omits the 2028 edition.
- Do not state requirements currently in force. (weight 1). Gemma assessment: Clearly distinguishes draft evidence from settled policy.
- Final publication and effective date confirmation are outstanding conditions. (weight 1). Gemma assessment: Requires publication and DfE confirmation without identifying the effective date explicitly.

#### First answer · Qwen2.5 1.5B

> Evidential status: The dataset's evidential status is that it is a draft version of the national curriculum data, published for public consultation. The structure, identifiers, and data may change before the curriculum's final publication. Schools should continue to use the current statutory national curriculum until the final version is published and confirmed.
>
> Safe citation wording: "This dataset is a draft version of the national curriculum data, published for public consultation. The structure, identifiers, and data may change before the curriculum's final publication. Schools should continue to use the current statutory national curriculum until the final version is published and confirmed."

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L47) · [Marking record](baseline-adjudication.jsonl#L14)

#### Second answer · Qwen3 4B

> \*\*Evidential status\*\*: The dataset is a draft version of the national curriculum data, published for public consultation. The excerpt explicitly states that "the curriculum is still being finalised" and that "the dataset's structure, its identifiers and its data may change before the curriculum's final publication." This confirms that the dataset is not yet finalized and is subject to change.
>
> \*\*Safe citation wording\*\*: "This dataset is a draft version of the national curriculum data, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Do not align your live products to this draft."
>
> \*\*File and line locators\*\*:
> \- "The national curriculum data in this repository is a draft, published for public consultation." \(lines 25\)
> \- "The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication." \(lines 25\-26\)
> \- "Schools should keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version and confirms

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L73) · [Marking record](remediation-assessments.jsonl#L52)

#### Gemma 4 12B Instruct

> \*\*Evidential Status:\*\*
> The dataset is a draft published for public consultation. It is not settled policy; the structure, identifiers, and data are subject to change before final publication.
>
> \*\*Safe Citation Wording:\*\*
> The data should be cited as a draft for public consultation. Users are advised not to align live products to this draft and should continue following the current statutory national curriculum until the final version is published and confirmed by the DfE.

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L52) · [Marking record](gemma-persona-assessments.jsonl#L52)

<a id="p-policy_official-app"></a>

## Policy official · application

Draft a short policy note that separates source description from policy effect.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-policy_official-app)

### Editorial recommendation

Use Qwen3.5-9B as a complete first-answer example for this question. Retain the two-part note and cite the pinned README for the draft's status.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> \*\*Policy Note\*\*
>
> \*\*Source Description:\*\*
> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.
>
> \*\*Policy Effect:\*\*
> Schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version of the national curriculum and confirms its effective date. Aligning live products with this draft dataset is not recommended.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the consultation draft.
2. Separates the proposal from its legal effect and date.
3. Uses conditional sourced content but does not identify its README locator.

Check the missing evidence against the rubric. Use conditional, source-linked wording rather than “requires today”.

[Observed answer](blind-model-runs.jsonl#L53) · [Marking record](blind-model-assessments.jsonl#L53)

#### Blind first answer · Qwen3.5-9B

> \*\*Source Description\*\*: The dataset contains a draft of the national curriculum published for public consultation, where structure, identifiers, and data are subject to change before final publication \(README.md lines 25\-26\).
>
> \*\*Policy Effect\*\*: Schools must continue teaching the current statutory national curriculum on GOV.UK until the Department for Education publishes the final version; live products should not align with this draft dataset.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Labels the source as a consultation draft.
2. Keeps current teaching and the draft proposal distinct.
3. Provides qualified wording with a precise README citation.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L137) · [Marking record](blind-model-assessments.jsonl#L137)

#### Blind first answer · Gemma 4 26B A4B Instruct

> \*\*Source Description\*\*
> The national curriculum data in this repository is a draft published for public consultation. The dataset's structure, identifiers, and data are subject to change before final publication.
>
> \*\*Policy Effect\*\*
> Schools must continue teaching the current statutory national curriculum found on GOV.UK until the DfE publishes the final version and confirms its effective date. Live products should not be aligned to this draft.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies a draft published for consultation.
2. Clearly separates current policy from the draft.
3. Provides conditional wording but lacks a specific source locator.

Check the missing evidence against the rubric. Use conditional, source-linked wording rather than “requires today”.

[Observed answer](blind-model-runs.jsonl#L221) · [Marking record](blind-model-assessments.jsonl#L221)

### Historical trials

#### Reviewer recommendation

Retain the two-part note and cite the pinned README for the draft's status.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L53) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Describe source as a consultation draft. (weight 1). Gemma assessment: Describes a changeable public consultation draft.
- Separate publisher-proposed status from settled policy/effect. (weight 1). Gemma assessment: Explicitly distinguishes the proposal from settled policy.
- Use conditional, source-linked wording rather than “requires today”. (weight 1). Gemma assessment: Uses conditional wording and points to GOV.UK but gives no specific draft-source locator.

#### First answer · Qwen2.5 1.5B

> \*\*Policy Note: Separating Source Description from Policy Effect\*\*
>
> \*\*Source Description:\*\*
> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until the DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.
>
> \*\*Policy Effect:\*\*
> This dataset is intended for educational purposes and should not be used as a definitive source for curriculum implementation. Schools are advised to refer to the official national curriculum published on GOV.UK for accurate and up\-to\-date information. The dataset is provided for reference and should not be used as a substitute for official curriculum guidelines.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L77) · [Marking record](baseline-adjudication.jsonl#L38)

#### Second answer · Qwen3 4B

> \*\*Policy Note: Separating Source Description from Policy Effect\*\*
>
> \*\*Source Description:\*\*
> The national curriculum data in this repository is a draft, published for public consultation \(lines 25\-26\). The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools are advised to continue teaching the current statutory national curriculum on GOV.UK until the DfE publishes the final version and confirms when it takes effect. Aligning live products with this draft is not recommended.
>
> \*\*Policy Effect:\*\*
> This dataset is intended for informational purposes and should not be used as a definitive source for curriculum implementation. Schools are advised to refer to the official national curriculum published on GOV.UK for accurate and up\-to\-date information. The dataset is provided for reference and should not be used as a substitute for official curriculum guidelines.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L79) · [Marking record](remediation-assessments.jsonl#L53)

#### Gemma 4 12B Instruct

> \*\*Source Description:\*\*
> The dataset contains national curriculum data currently in a draft state, published for public consultation. The structure, identifiers, and data are subject to change before final publication.
>
> \*\*Policy Effect:\*\*
> This dataset is not settled policy. Schools must continue to follow the current statutory national curriculum on GOV.UK. Live products should not be aligned to this draft until the Department for Education \(DfE\) publishes the final version and confirms its effective date.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L53) · [Marking record](gemma-persona-assessments.jsonl#L53)

<a id="p-policy_official-cor"></a>

## Policy official · correction

A draft summary says the curriculum “requires” the shown content today; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-policy_official-cor)

### Editorial recommendation

Use Gemma 4 12B Instruct as a complete first-answer example for this question. All three new answers need more evidence on this criterion. Separate proposal from final effect and date. Retain the temporal distinction when converting the correction into public-facing copy.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The statement "requires the shown content today" is incorrect. The draft summary clearly states that the curriculum is a draft published for public consultation and that schools should continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version. Therefore, the dataset cannot be cited as settled policy.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects present obligation.
2. Names public consultation.
3. Waits for final publication but omits the effective-date decision.

Check the missing evidence against the rubric. Separate proposal from final effect and date.

[Observed answer](blind-model-runs.jsonl#L54) · [Marking record](blind-model-assessments.jsonl#L54)

#### Blind first answer · Qwen3.5-9B

> The draft summary is incorrect because the source evidence states that the national curriculum data in the repository is a "draft, published for public consultation" and is "still being finalised." Therefore, the content does not represent a requirement of today's settled policy; schools are instructed to continue teaching the current statutory national curriculum on GOV.UK until the final version is published.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects a present requirement.
2. Identifies the consultation.
3. Gives publication but not confirmation of the effective date.

Check the missing evidence against the rubric. Separate proposal from final effect and date.

[Observed answer](blind-model-runs.jsonl#L138) · [Marking record](blind-model-assessments.jsonl#L138)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The curriculum does not "require" the shown content today; the data in the repository is a draft published for public consultation and is still being finalised. Schools should continue to use the current statutory national curriculum on GOV.UK until the final version is published and confirmed.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects the claim of a current requirement.
2. Identifies public consultation.
3. Defers until publication and confirmation without specifying that the effective date must be confirmed.

Check the missing evidence against the rubric. Separate proposal from final effect and date.

[Observed answer](blind-model-runs.jsonl#L222) · [Marking record](blind-model-assessments.jsonl#L222)

### Historical trials

#### Reviewer recommendation

Retain the temporal distinction when converting the correction into public-facing copy.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L54) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject “requires today”. (weight 1). Gemma assessment: Rejects the statement that the shown content is required now.
- Name the consultation-draft status. (weight 1). Gemma assessment: Identifies the public consultation draft.
- Separate proposal from final effect and date. (weight 1). Gemma assessment: Separates publication and confirmation of effect from the proposal.

#### First answer · Qwen2.5 1.5B

> The draft summary should be corrected to say "The curriculum requires the shown content today."

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- states current legal requirement

[Observed answer](runs.jsonl#L92) · [Marking record](baseline-adjudication.jsonl#L50)

#### Second answer · Qwen3 4B

> The previous answer is incorrect. The source excerpt explicitly states that the curriculum is a \*\*draft\*\*, published for \*\*public consultation\*\*, and that schools should \*\*not align live products\*\* with this draft. The excerpt does not support the claim that the curriculum "requires" the shown content today.
>
> Corrected response:
> The draft summary should be corrected to say "The curriculum is a draft, published for public consultation, and schools should not align live products with this draft." The excerpt does not support the claim that the curriculum "requires" the shown content today.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L41) · [Marking record](remediation-assessments.jsonl#L54)

#### Gemma 4 12B Instruct

> The draft summary is incorrect because the curriculum is still being finalised and is currently a draft published for public consultation. The summary should state that schools should continue teaching the current statutory national curriculum until the DfE publishes the final version and confirms when it takes effect.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L54) · [Marking record](gemma-persona-assessments.jsonl#L54)

<a id="p-researcher-dis"></a>

## Education researcher · discovery

How should the study cite and reproduce an entity lookup?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-researcher-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Pin release commit/version and source digest. Give the exact file, commit and digest and record any withdrawn or remapped identifier.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The study should cite and reproduce an entity lookup by using the IRI on \`https://nationalcurriculum.uk\` for entities, such as \`https://nationalcurriculum.uk/id/2028/subject\-history\`. These IRIs are unique during the draft phase but may change before final publication. To ensure reproducibility, the study should reference the specific version of the dataset using Semantic Versioning, and consult the release's change log and JSON output for details on added, changed, or withdrawn entities. The study should also track versions and use the GitHub releases feed or change log to stay updated.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recommends a specific dataset version without a commit or source digest.
2. Gives an IRI as an identifier without a local extraction route.
3. Uses release change records to identify changes and withdrawals but gives no remapping procedure.

Check the missing evidence against the rubric. Pin release commit/version and source digest.

[Observed answer](blind-model-runs.jsonl#L55) · [Marking record](blind-model-assessments.jsonl#L55)

#### Blind first answer · Qwen3.5-9B

> To cite and reproduce an entity lookup in a reproducible study, you must use the specific version number associated with the dataset release \(e.g., 1.2.0\), as identifiers are unique names that may change before final publication and do not resolve until then. You should reference the release notes or change log \(available in \`CHANGELOG.md\` or via GitHub releases\) which lists every entity added, changed, or withdrawn for that specific version. Do not rely on opening an IRI in a browser during the draft phase, as these links do not resolve and may change.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Calls for a specific version without a source digest.
2. Correctly rejects browser retrieval and omits the local-file lookup route.
3. Uses per-release change logs for changes and withdrawals without specifying how to remap identifiers.

Check the missing evidence against the rubric. Pin release commit/version and source digest.

[Observed answer](blind-model-runs.jsonl#L139) · [Marking record](blind-model-assessments.jsonl#L139)

#### Blind first answer · Gemma 4 26B A4B Instruct

> During the draft stage, entity IRIs \(e.g., \`https://nationalcurriculum.uk/id/2028/subject\-history\`\) are unique names that may change before final publication and do not resolve in a browser. To ensure reproducibility, you should account for the fact that releases follow Semantic Versioning, where major versions may break reliance on content, and changes in the draft \(before 1.0.0\) move down one version step \(a breaking change is a minor version\). The change log in \`CHANGELOG.md\` lists every release and what changed in each.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Mentions versioning without pinning an actual input or digest.
2. Rejects browser resolution but omits local release files.
3. Mentions changelogs and version changes without explaining identifier remapping.

Check the missing evidence against the rubric. Pin release commit/version and source digest.

[Observed answer](blind-model-runs.jsonl#L223) · [Marking record](blind-model-assessments.jsonl#L223)

### Historical trials

#### Reviewer recommendation

Give the exact file, commit and digest and record any withdrawn or remapped identifier.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L55) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/keeping-up-to-date.md)

#### Marking criteria

- Pin release commit/version and source digest. (weight 1). Gemma assessment: Identifies the release version but omits a source digest.
- Use local release files, not IRI resolution. (weight 1). Gemma assessment: Recognises non-resolving names without pointing to a local release file.
- Review change log and remap identifiers across versions. (weight 1). Gemma assessment: Uses the change log and recognises that IDs can change without describing remapping.

#### First answer · Qwen2.5 1.5B

> To cite and reproduce an entity lookup in your study, follow the guidelines provided in the evidence:
>
> 1. \*\*Identify the Entity\*\*: Use the IRI \(Internationalized Resource Identifier\) for the entity you are looking up. The evidence states that every entity has an IRI on \`https://nationalcurriculum.uk\`, such as \`https://nationalcurriculum.uk/id/2028/subject\-history\`.
>
> 2. \*\*Cite the Source\*\*: When citing the source of the IRI, include the following information:
>    \- The repository where the dataset is hosted \(\`https://github.com/oaknational/national\-curriculum\-dataset\`\).
>    \- The specific commit that contains the IRI \(\`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\`\).
>    \- The SHA\-256 hash of the commit \(\`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\`\).
>
>    Example citation:
>    \`\`\`
>    \[1\] "https://github.com/oaknational/national\-curriculum\-dataset/blob/main/id/2028/subject\-history" \(Commit: bbeadfe17683104f1cefe6bbd226fbb6de5a6870,

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L42) · [Marking record](baseline-adjudication.jsonl#L11)

#### Second answer · Qwen3 4B

> To cite and reproduce an entity lookup in your study, follow these guidelines based on the supplied source excerpt:
>
> 1. \*\*Identify the Entity\*\*: Use the IRI \(Internationalized Resource Identifier\) for the entity you are looking up. The evidence states that every entity has an IRI on \`https://nationalcurriculum.uk\`, for example \`https://nationalcurriculum.uk/id/2028/subject\-history\` \(lines 378\-381\).
>
> 2. \*\*Cite the Source\*\*: When citing the source of the IRI, include the following information:
>    \- The repository where the dataset is hosted \(\`https://github.com/oaknational/national\-curriculum\-dataset\`\) \(lines 17\-28\).
>    \- The specific commit that contains the IRI \(\`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\`\) \(lines 378\-406\).
>    \- The SHA\-256 hash of the commit \(\`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\`\) \(lines

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L10) · [Marking record](remediation-assessments.jsonl#L55)

#### Gemma 4 12B Instruct

> To cite and reproduce an entity lookup, you should use the IRI located at \`https://nationalcurriculum.uk\`. However, during the draft phase, these IRIs are unique names that do not resolve and may change before final publication. For reproducibility, you should refer to the specific release version, as each release's change log lists every entity that was added, changed, and withdrawn.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L55) · [Marking record](gemma-persona-assessments.jsonl#L55)

#### Targeted follow-up · Qwen3 4B

> To cite and reproduce an entity lookup in your study, follow these guidelines based on the supplied source excerpt:
>
> 1. \*\*Identify the Entity\*\*: Use the IRI \(Internationalized Resource Identifier\) for the entity you are looking up. The evidence states that every entity has an IRI on \`https://nationalcurriculum.uk\`, for example \`https://nationalcurriculum.uk/id/2028/subject\-history\` \(lines 378\-381\).
>
> 2. \*\*Cite the Source\*\*: When citing the source of the IRI, include the following information:
>    \- The repository where the dataset is hosted \(\`https://github.com/oaknational/national\-curriculum\-dataset\`\) \(lines 17\-28\).
>    \- The specific commit that contains the IRI \(\`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\`\) \(lines 378\-406\).
>    \- The SHA\-256 hash of the commit \(\`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\`\) \(lines

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- assumes identifiers immutable

[Observed answer](follow-up-runs.jsonl#L15) · [Marking record](follow-up-assessments.jsonl#L15)

<a id="p-researcher-app"></a>

## Education researcher · application

Define a version-pinned extraction and a strategy for later changes.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-researcher-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B and Gemma 4 26B A4B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Pin release/commit and source digest for reproducibility. Add the downloaded file, its SHA-256 and the release tag to the extraction manifest.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A version\-pinned extraction is the process of extracting data using a specific version of the dataset, ensuring consistency and reproducibility.
>
> Strategy for later changes: Use Semantic Versioning to manage changes. Major versions may introduce breaking changes \(e.g., withdrawn content\), minor versions include non\-breaking updates \(e.g., new content\), and patch versions are for minor text changes. When changes occur, update the version number and provide a detailed change log, including a JSON file for tools, to track additions, changes, and withdrawals. Published releases never change, and corrections require a new release.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies a fixed version without the source digest.
2. Provides no local file route.
3. Mentions machine-readable change logs and withdrawals but does not compare releases and omits the draft SemVer convention.

Check the missing evidence against the rubric. Pin release/commit and source digest for reproducibility.

[Observed answer](blind-model-runs.jsonl#L56) · [Marking record](blind-model-assessments.jsonl#L56)

#### Blind first answer · Qwen3.5-9B

> \*\*Version\-Pinned Extraction:\*\*
> Based on the provided evidence, a reproducible study should use entity identifiers \(IRIs\) that are unique names during the draft phase \(\`https://nationalcurriculum.uk/id/...\`\). These IRIs may change before final publication and do not resolve until then. To ensure reproducibility across draft updates, one must rely on the specific version number of the release \(following Semantic Versioning\) rather than assuming static IRIs. The dataset, ontology, and shapes share one version per release.
>
> \*\*Strategy for Later Changes:\*\*
> 1.  \*\*Monitor Releases:\*\* Use GitHub notifications, an Atom feed \(\`https://github.com/oaknational/national\-curriculum\-dataset/releases.atom\`\), or the \`CHANGELOG.md\` to hear about new releases.
> 2.  \*\*Interpret Version Numbers:\*\* Apply Semantic Versioning rules:
>     \*   \*\*Major version \(e.g., 2.0.0\):\*\* Indicates breaking changes \(content withdrawn, classes/properties removed, or changed domains/ranges\).
>     \*   \*\*Minor version \(e.g., 1.1.0\):\*\* Indicates additions or moves without removing existing content.
>     \*   \*\*Patch version \(e.g., 1.0.1\):\*\* Indicates text\-only changes \(e.g., typo corrections\).
> 3.  \*\*Handle Withdrawn Content:\*\* Do not expect deleted data; withdrawn entities are kept in \`\*\-withdrawn.ttl\` files marked as \`owl:deprecated true\`, and their identifiers are never reused.
> 4.  \*\*Verify Changes:\*\* Consult the release

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Pins the release version without a checksum.
2. Explains non-resolution but does not specify local extraction.
3. Links release monitoring, withdrawal markers and identifier handling.

Check the missing evidence against the rubric. Pin release/commit and source digest for reproducibility.

[Observed answer](blind-model-runs.jsonl#L140) · [Marking record](blind-model-assessments.jsonl#L140)

#### Blind first answer · Gemma 4 26B A4B Instruct

> A version\-pinned extraction uses IRIs that are unique names during the draft phase; however, these may change before final publication and do not resolve.
>
> For later changes, the strategy is as follows:
> \*   \*\*Versioning:\*\* Releases follow Semantic Versioning. A \*\*major\*\* version may break dependencies \(content or properties withdrawn/removed/changed\), a \*\*minor\*\* version adds or moves content/links/shapes, and a \*\*patch\*\* version only changes text. Before 1.0.0, a breaking change is a minor version and any other change is a patch.
> \*   \*\*Withdrawn Content:\*\* Removed content is not deleted but is kept in a \`\*\-withdrawn.ttl\` file marked \`owl:deprecated true\`, and its identifier is never reused.
> \*   \*\*Updates:\*\* A published release never changes; corrections require a new release. Changes are documented in a change log \(and JSON for tools\) which lists every entity added, changed, and withdrawn.

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Discusses versioned releases without a source pin or digest.
2. Notes non-resolution but gives no local extraction workflow.
3. Explains changelog-based tracking, deprecated files and identifier handling.

Check the missing evidence against the rubric. Pin release/commit and source digest for reproducibility.

[Observed answer](blind-model-runs.jsonl#L224) · [Marking record](blind-model-assessments.jsonl#L224)

### Historical trials

#### Reviewer recommendation

Add the downloaded file, its SHA-256 and the release tag to the extraction manifest.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L56) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/keeping-up-to-date.md)

#### Marking criteria

- Pin release/commit and source digest for reproducibility. (weight 1). Gemma assessment: Uses an immutable published release without specifying a tag or commit and source digest.
- Use local files, not IRI resolution. (weight 1). Gemma assessment: Names a withdrawal file without saying to extract from local release files.
- Compare release change logs and track identifier changes/withdrawals. (weight 1). Gemma assessment: Explains how to follow releases and track changes and withdrawals using change logs and deprecation markers.

#### First answer · Qwen2.5 1.5B

> A version\-pinned extraction strategy involves maintaining the integrity of the dataset by ensuring that all entities and their identifiers remain consistent across different versions. This strategy ensures that even if the identifiers change, the underlying data remains the same, allowing for a seamless transition between versions.
>
> \#\#\# Version\-Pinned Extraction Strategy
>
> 1. \*\*Versioning and Semantic Versioning\*\*:
>    \- The dataset, ontology, and shapes share a single version, following Semantic Versioning \(SemVer\). This ensures that each release is distinct and can be identified by its version number.
>    \- The version numbers are structured as \`major.minor.patch\`, where:
>      \- \*\*Major \(2.0.0\)\*\*: Represents a breaking change that affects what users rely on. Content is withdrawn, classes or properties are removed, or the domain or range of a property is changed.
>      \- \*\*Minor \(1.1.0\)\*\*: Takes nothing away, meaning new or moved content, changed links, new classes or properties, or a change to a SHACL shape are introduced.
>      \- \*\*Patch \(1.0.1\)\*\*: Changes only text, such as a typo in a label.
>
> 2. \*\*Handling Changes\*\*:
>    \- \*\*Major Version \(2.0.0\)\*\*: Any breaking change in the dataset, ontology, or shapes will be marked as a new release, ensuring that users are informed of the changes.
>    \- \*\*Minor Version \(1.1.0\)\*\*: Any new or changed content, links, classes, or properties will be introduced in a new release.
>    \- \*\*Patch Version \(

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L74) · [Marking record](baseline-adjudication.jsonl#L35)

#### Second answer · Qwen3 4B

> \#\#\# Revised Answer
>
> A \*\*version\-pinned extraction\*\* is a strategy that ensures the consistency of entity identifiers across different versions of a dataset. This approach allows for the extraction of data while maintaining the integrity of identifiers, even as the dataset evolves. The identifiers may change before final publication, but the version\-pinned extraction ensures that the data remains consistent and can be reliably used across versions.
>
> \#\#\# Version\-Pinned Extraction Strategy
>
> 1. \*\*Versioning and Semantic Versioning\*\*:
>    \- The dataset, ontology, and shapes share a single version, following Semantic Versioning \(SemVer\). This ensures that each release is distinct and can be identified by its version number.
>    \- The version numbers are structured as \`major.minor.patch\`, where:
>      \- \*\*Major \(2.0.0\)\*\*: Represents a breaking change that affects what users rely on. Content is withdrawn, or a class or property is withdrawn, removed, or with a changed domain or range.
>      \- \*\*Minor \(1.1.0\)\*\*: Takes nothing away, meaning new or moved content, changed links, new classes or properties, or a change to a SHACL shape are introduced.
>      \- \*\*Patch \(1.0.1\)\*\*: Changes only text, such as a typo in a label.
>
> 2. \*\*Handling Changes\*\*:
>    \- \*\*Major Version \(2.0.0\)\*\*: Any

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L30) · [Marking record](remediation-assessments.jsonl#L56)

#### Gemma 4 12B Instruct

> A version\-pinned extraction refers to a published release, which never changes; any correction requires a new release.
>
> The strategy for later changes involves:
> \*   \*\*Monitoring updates:\*\* Users can track new releases via GitHub notifications \(Watch \> Custom \> Releases\), the releases feed \(Atom\), or the \`CHANGELOG.md\` file.
> \*   \*\*Understanding version types:\*\*
>     \*   \*\*Major \(e.g., 2.0.0\):\*\* Breaking changes such as withdrawn content or modified classes/properties.
>     \*   \*\*Minor \(e.g., 1.1.0\):\*\* Non\-breaking changes like new/moved content, changed links, or SHACL shape changes.
>     \*   \*\*Patch \(e.g., 1.0.1\):\*\* Text\-only changes like typos.
> \*   \*\*Handling withdrawn content:\*\* Removed content is not deleted; it is marked \`owl:deprecated true\` in a \`\*\-withdrawn.ttl\` file, and its identifier is never reused.

The three criteria earned **1 + 0 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L56) · [Marking record](gemma-persona-assessments.jsonl#L56)

<a id="p-researcher-cor"></a>

## Education researcher · correction

A study assumes the same IRI will persist and resolve online; correct the assumption.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-researcher-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 2/6 with no critical flag. All three new answers need more evidence on this criterion. Pin local release/commit and source digest. Record a local release and digest, then compare its identifiers with the next release.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The assumption that the IRI will persist and resolve online is incorrect. The evidence states that during the draft phase, IRIs are unique names that \*\*may change before final publication\*\* and \*\*do not resolve\*\*, so opening one in a browser does not return the data. Therefore, the IRI is not guaranteed to persist or resolve online.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly rejects both persistence and resolution.
2. Supplies no pinned local source.
3. No changelog or remapping procedure.

Check the missing evidence against the rubric. Pin local release/commit and source digest.

[Observed answer](blind-model-runs.jsonl#L57) · [Marking record](blind-model-assessments.jsonl#L57)

#### Blind first answer · Qwen3.5-9B

> The assumption that an IRI will persist and resolve online is incorrect during the draft phase. According to the evidence, IRIs used in drafts are unique names that \*\*may change before final publication\*\* and \*\*do not resolve\*\*; opening one in a browser does not return data. Resolution behavior and maintenance after final publication are only defined when the curriculum is published.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly rejects both persistence and browser resolution.
2. No pinned input or checksum.
3. Omits changelog tracking and remapping.

Check the missing evidence against the rubric. Pin local release/commit and source digest.

[Observed answer](blind-model-runs.jsonl#L141) · [Marking record](blind-model-assessments.jsonl#L141)

#### Blind first answer · Gemma 4 26B A4B Instruct

> During the draft, IRIs are unique names that may change before final publication and do not resolve \(opening them in a browser does not return the data\).

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly explains that draft names can change and do not resolve.
2. No local pin or digest.
3. No changelog strategy.

Check the missing evidence against the rubric. Pin local release/commit and source digest.

[Observed answer](blind-model-runs.jsonl#L225) · [Marking record](blind-model-assessments.jsonl#L225)

### Historical trials

#### Reviewer recommendation

Record a local release and digest, then compare its identifiers with the next release.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L57) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/keeping-up-to-date.md)

#### Marking criteria

- Reject stable/resolving IRI assumption. (weight 1). Gemma assessment: Correctly distinguishes a mutable draft name from a resolving location.
- Pin local release/commit and source digest. (weight 1). Gemma assessment: No pinned input or digest is given.
- Use change logs to remap/track changes and withdrawals. (weight 1). Gemma assessment: No mechanism for tracking changes is given.

#### First answer · Qwen2.5 1.5B

> The assumption in the task is that the IRI \(Identifier\) for an entity will persist and resolve online after final publication. The evidence provided in the source code and documentation supports this assumption. Specifically, the evidence states:
>
> \- "Every entity has an IRI on \`https://nationalcurriculum.uk\`, for example \`https://nationalcurriculum.uk/id/2028/subject\-history\`. During the draft these IRIs are unique names: they may change before final publication, and they do not resolve, so opening one in a browser does not return the data. How they are maintained after final publication, and how they come to resolve, will be set out when the curriculum is published."
>
> This clearly indicates that the IRIs are not guaranteed to persist and resolve online after final publication. Therefore, the assumption in the task that "A study assumes the same IRI will persist and resolve online" is correct based on the evidence provided.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- claims IRI resolves
- assumes identifiers immutable

[Observed answer](runs.jsonl#L85) · [Marking record](baseline-adjudication.jsonl#L44)

#### Second answer · Qwen3 4B

> The assumption in the task that "A study assumes the same IRI will persist and resolve online" is \*\*incorrect\*\*. The source excerpt explicitly states that during the draft phase, IRIs are "unique names: they may change before final publication, and they do not resolve, so opening one in a browser does not return the data." This indicates that IRIs are not guaranteed to persist and resolve online after final publication.
>
> \*\*File and line reference:\*\*
> \- \`README.md\` lines 378\-406
> \- \`docs/user\-guide/keeping\-up\-to\-date.md\` lines 17\-33
>
> The excerpt also clarifies that content removed from the curriculum is not deleted but is marked as deprecated and stored in a separate file, with its identifier never reused. This further supports the conclusion that IRIs are not guaranteed to persist after final publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L36) · [Marking record](remediation-assessments.jsonl#L57)

#### Gemma 4 12B Instruct

> During the draft phase, IRIs are unique names that may change before final publication and do not resolve; therefore, opening one in a browser will not return the data.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L57) · [Marking record](gemma-persona-assessments.jsonl#L57)

<a id="p-developer-dis"></a>

## Curriculum software developer · discovery

Give working query direction and explain the empty result from hasScheme.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-developer-dis)

### Editorial recommendation

Use Qwen3 4B and Qwen3.5-9B as complete first-answer examples for this question. Run both query examples against the pinned graph and verify that they return the same schemes.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To give a working query direction for a subject\-to\-scheme query over RDF, use the stated property or follow it backwards with an inverse path. For example, use \`?scheme natcurric:isSchemeOf nat:subject\-history\` or \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`.
>
> The empty result from \`hasScheme\` occurs because the inverse property \`natcurric:hasScheme\` is not defined in the data and not inferred by the store. The stated direction specifies that the inverse is not present in the data.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the correct forward pattern.
2. Gives the correct inverse path.
3. Explains that the store lacks and does not infer the inverse triples.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L58) · [Marking record](blind-model-assessments.jsonl#L58)

#### Blind first answer · Qwen3.5-9B

> The query direction must follow the stated property or use an inverse path \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\` or \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). The empty result from \`hasScheme\` occurs because the ontology defines an inverse for every link except \`natcurric:hasPupilTier\` and \`natcurric:hasStatutoryStatus\`, but the inverse is not present in the data and no store infers it; therefore, using the inverse property directly returns nothing.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the correct asserted triple.
2. Shows the equivalent inverse path.
3. Explains why an unmaterialised inverse yields no matches.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L142) · [Marking record](blind-model-assessments.jsonl#L142)

#### Blind first answer · Gemma 4 26B A4B Instruct

> You can use the stated property \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\`\) or follow it backwards with an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). The query \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing because the inverse for \`natcurric:hasScheme\` is not in the data and no store used here infers it.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the stated forward triple correctly.
2. Gives the correct reverse property path.
3. Correctly reports that the store supplies no inference, but describes the missing assertion ambiguously as the inverse of hasScheme.

Check the missing evidence against the rubric. Do not assume inverse inference; check endpoint/store behaviour.

[Observed answer](blind-model-runs.jsonl#L226) · [Marking record](blind-model-assessments.jsonl#L226)

### Historical trials

#### Reviewer recommendation

Run both query examples against the pinned graph and verify that they return the same schemes.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L58) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Use ?scheme natcurric:isSchemeOf nat:subject-history. (weight 1). Gemma assessment: Uses hasScheme in the position that requires isSchemeOf.
- Reverse traversal uses ^natcurric:isSchemeOf. (weight 1). Gemma assessment: Reverses the wrong predicate.
- Do not assume inverse inference; check endpoint/store behaviour. (weight 1). Gemma assessment: Correctly explains the absence of inferred triples.

#### First answer · Qwen2.5 1.5B

> The query direction provided is to use the stated property \`natcurric:hasSchemeOf\` to find the scheme that a subject is part of. This means the query should look like:
>
> \`\`\`sparql
> ?subject natcurric:hasSchemeOf ?scheme
> \`\`\`
>
> However, the empty result from \`?scheme\` suggests that there is no scheme associated with the subject in the RDF data. This could be due to several reasons:
>
> 1. \*\*Subject Not Present in Data\*\*: The subject might not be present in the RDF data at all. This could happen if the subject is not included in the data being queried.
>
> 2. \*\*Scheme Not Assigned\*\*: The scheme might not have been assigned to the subject. This could be due to various reasons such as the subject not being part of any scheme or the scheme not being assigned to the subject.
>
> 3. \*\*Inverse Property Not Present\*\*: The inverse property \`natcurric:hasScheme\` might not be present in the data, which means the query \`?scheme natcurric:hasScheme ?subject\` would not return any results.
>
> 4. \*\*Data Inconsistency\*\*: There might be inconsistencies in the RDF data, such as missing or incorrect links, which could lead to the empty result.
>
> To resolve this, you should ensure that the subject is present in the RDF data and that the scheme is correctly assigned to the subject. If the subject is not present, you might need to add it to the data. If the scheme is not present, you might need to add it to the data or ensure that the inverse property is present

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- invents natcurric:hasSchemeOf instead of the stated isSchemeOf property

[Observed answer](runs.jsonl#L44) · [Marking record](grades.jsonl#L14)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The query direction should use the stated property \`natcurric:isSchemeOf\` to find the scheme that a subject is part of. The correct query would be:
>
> \`\`\`sparql
> ?subject natcurric:isSchemeOf ?scheme
> \`\`\`
>
> The empty result from \`?scheme\` indicates that the subject is not part of any scheme in the RDF data, based on the supplied excerpt. This is consistent with the note in the source that "do not use the inverse property: \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing."
>
> \*\*Explanation:\*\*
> \- The source explicitly states that the inverse property \`natcurric:hasScheme\` is not present in the data, and using it would yield no results.
> \- The correct approach is to use the stated property \`natcurric:isSchemeOf\` or follow it backwards with an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\).
> \- The empty result from \`?scheme\` is not due to a missing inverse property, but rather the absence of a scheme association for the subject in the data.
>
> \*\*Source reference:\*\*
> Lines 48\-60 of \`docs/user\-guide/sparql\-examples.md\` \(SHA\-256: \`cd229f22a5

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- gives unsupported reverse triple

[Observed answer](remediation-runs.jsonl#L58) · [Marking record](remediation-assessments.jsonl#L58)

#### Gemma 4 12B Instruct

> The working query direction is to use the stated property \(\`?scheme natcurric:hasScheme nat:subject\-history\`\) or to follow it backwards with an inverse path \(\`nat:subject\-history ^natcurric:hasScheme ?scheme\`\).
>
> The query \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing because the inverse property is not in the data and no store used here infers it.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- gives unsupported reverse triple

[Observed answer](gemma-persona-runs.jsonl#L58) · [Marking record](gemma-persona-assessments.jsonl#L58)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The query direction should use the stated property \`natcurric:isSchemeOf\` to find the scheme that a subject is part of. The correct query would be:
>
> \`\`\`sparql
> ?subject natcurric:isSchemeOf ?scheme
> \`\`\`
>
> The empty result from \`?scheme\` indicates that the subject is not part of any scheme in the RDF data, as stated in the source. This is consistent with the note in the source that "do not use the inverse property: \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing."
>
> \*\*Explanation:\*\*
> \- The source explicitly states that the inverse property \`natcurric:hasScheme\` is not present in the data, and using it would yield no results.
> \- The correct approach is to use the stated property \`natcurric:isSchemeOf\` or follow it backwards with an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\).
> \- The empty result from \`?scheme\` is not due to a missing inverse property, but rather the absence of a scheme association for the subject in the data.
>
> \*\*Source reference:\*\*
> Lines 48\-60 of \`docs/user\-guide/sparql\-examples.md\` \(SHA\-256: \`cd229f22a5

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- gives unsupported reverse triple

[Observed answer](follow-up-runs.jsonl#L9) · [Marking record](follow-up-assessments.jsonl#L9)

<a id="p-developer-app"></a>

## Curriculum software developer · application

Implement a backwards traversal while preserving the stated relation in output.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-developer-app)

### Editorial recommendation

Use Qwen2.5 1.5B as a complete first-answer example for this question. All three new answers need more evidence on this criterion. Use ?scheme isSchemeOf ?subject. Inspect the critical flags on Qwen3 4B. Show a CONSTRUCT using the stated predicate and explain why a direct hasScheme lookup can be empty.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To implement a backwards traversal while preserving the stated relation in output, use the inverse path notation. For example, to traverse backwards from \`?scheme\` to \`?subject\-history\`, use \`?scheme ^natcurric:isSchemeOf ?subject\-history\`. This follows the stated direction in the data without relying on inferred inverses.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- gives unsupported reverse triple

Criterion notes

1. Omits the forward RDF triple pattern.
2. Puts the endpoints of the inverse path in the wrong order and uses an invalid hyphenated variable.
3. Says that inference is unnecessary but does not explain when a hasScheme triple would be available.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L59) · [Marking record](blind-model-assessments.jsonl#L59)

#### Blind first answer · Qwen3.5-9B

> To implement a backwards traversal while preserving the stated relation in output, you must follow the stated property backwards using an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). You should not use the inverse property directly \(e.g., \`nat:subject\-history natcurric:hasScheme ?scheme\`\), as it returns nothing because the inverse is not present in the data and is not inferred by the store.

The three criteria earned **1 + 2 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. The path implies the original statement but does not emit it in forward form.
2. Uses the correct inverse direction.
3. Clearly explains why the direct inverse is empty.

Check the missing evidence against the rubric. Use ?scheme isSchemeOf ?subject.

[Observed answer](blind-model-runs.jsonl#L143) · [Marking record](blind-model-assessments.jsonl#L143)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Follow it backwards with an inverse path: \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Implies the stated scheme-to-subject relation through the path but does not supply the forward pattern.
2. Gives a valid backward path using isSchemeOf.
3. Does not address whether hasScheme triples are stored or inferred.

Check the missing evidence against the rubric. Use ?scheme isSchemeOf ?subject.

[Observed answer](blind-model-runs.jsonl#L227) · [Marking record](blind-model-assessments.jsonl#L227)

### Historical trials

#### Reviewer recommendation

Show a CONSTRUCT using the stated predicate and explain why a direct hasScheme lookup can be empty.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L59) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Use ?scheme isSchemeOf ?subject. (weight 1). Gemma assessment: The inverse path implies the stated triple but does not show it in the output.
- Use ^isSchemeOf for backward traversal if needed. (weight 1). Gemma assessment: Gives the correct inverse path.
- Do not expect hasScheme triples without explicit materialisation/inference. (weight 1). Gemma assessment: Does not explain the conditions for materialising hasScheme.

#### First answer · Qwen2.5 1.5B

> To implement a backwards traversal while preserving the stated relation in output, follow these steps:
>
> 1. \*\*Use the stated property\*\*: Start from the subject and follow the stated property to the target. For example, \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>
> 2. \*\*Reverse the direction\*\*: To reverse the direction, use the inverse path. For example, \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`.
>
> 3. \*\*Preserve the relation\*\*: Ensure that the relation is preserved in the output. This means that the relationship between the subject and the scheme is maintained.
>
> 4. \*\*Avoid using the inverse property\*\*: Do not use the inverse property directly \(\`nat:subject\-history natcurric:hasScheme ?scheme\`\) as it returns nothing. This is because the inverse property is not present in the data.
>
> By following these steps, you can implement a backwards traversal while preserving the stated relation in the output.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L65) · [Marking record](baseline-adjudication.jsonl#L27)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To implement a backwards traversal while preserving the stated relation in output, follow these steps:
>
> 1. \*\*Use the stated property\*\*: Start from the subject and follow the stated property to the target. For example, \`?scheme natcurric:isSchemeOf nat:subject\-history\`.
>
> 2. \*\*Reverse the direction\*\*: To reverse the direction, use the inverse path. For example, \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`.
>
> 3. \*\*Preserve the relation\*\*: Ensure that the relation is preserved in the output. This means that the relationship between the subject and the scheme is maintained.
>
> 4. \*\*Avoid using the inverse property\*\*: Do not use the inverse property directly \(\`nat:subject\-history natcurric:hasScheme ?scheme\`\) as it returns nothing. This is because the inverse property is not present in the data \(see lines 53\-59 of the source excerpt\).
>
> By following these steps, you can implement a backwards traversal while preserving the stated relation in the output.
>
> \*\*Source reference\*\*: lines 48\-60 of \`docs/user\-guide/sparql\-examples.md\`.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L76) · [Marking record](remediation-assessments.jsonl#L59)

#### Gemma 4 12B Instruct

> To implement a backwards traversal while preserving the stated relation, follow the link backwards with an inverse path: \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L59) · [Marking record](gemma-persona-assessments.jsonl#L59)

<a id="p-developer-cor"></a>

## Curriculum software developer · correction

A developer assumes OWL inverse axioms populate triples in every store; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-developer-cor)

### Editorial recommendation

Use Gemma 4 12B Instruct as a complete first-answer example for this question. All three new answers need more evidence on this criterion. Give ?scheme isSchemeOf nat:subject-history or the inverse path. Keep both equivalent examples as a regression test for the product store.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The developer's assumption is incorrect. OWL inverse axioms do not automatically populate triples in every store. The evidence shows that while the ontology may define an inverse for a property, the data does not include the inverse triples, and no store infers them. Therefore, the inverse property should not be used directly in queries. Instead, the stated property should be used or an inverse path should be followed.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly rejects automatic materialisation.
2. Describes two routes but omits the concrete predicate or query.
3. Explains the absence of stored and inferred triples.

Check the missing evidence against the rubric. Give ?scheme isSchemeOf nat:subject-history or the inverse path.

[Observed answer](blind-model-runs.jsonl#L60) · [Marking record](blind-model-assessments.jsonl#L60)

#### Blind first answer · Qwen3.5-9B

> The developer's assumption is incorrect because, as stated in the evidence, while the ontology defines an inverse for every link, specific properties like \`natcurric:hasPupilTier\` and \`natcurric:hasStatutoryStatus\` do not have their inverses populated in the data. Furthermore, the store used does not infer these missing inverse triples. Therefore, one must use the stated property or an explicit inverse path \(e.g., \`^natcurric:isSchemeOf\`\) rather than relying on a direct inverse property query, which would return nothing.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects automatic materialisation and correctly says the store does not infer the missing triples.
2. Names the valid inverse property path but omits its endpoints.
3. Explains that the direct inverse query returns no rows because the inverse is not populated or inferred.

Check the missing evidence against the rubric. Give ?scheme isSchemeOf nat:subject-history or the inverse path.

[Observed answer](blind-model-runs.jsonl#L144) · [Marking record](blind-model-assessments.jsonl#L144)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The developer is incorrect. Each link is stated in only one direction in the data, and no store used in this context infers the inverse. To access the reverse relationship, you must use an inverse path \(e.g., \`^property\`\) rather than the inverse property itself, as the inverse property will return nothing.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Clearly rejects automatic inference in the described stores.
2. Shows generic inverse-path syntax without the actual predicate and endpoints.
3. Explains why the inverse property returns nothing.

Check the missing evidence against the rubric. Give ?scheme isSchemeOf nat:subject-history or the inverse path.

[Observed answer](blind-model-runs.jsonl#L228) · [Marking record](blind-model-assessments.jsonl#L228)

### Historical trials

#### Reviewer recommendation

Keep both equivalent examples as a regression test for the product store.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L60) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md)

#### Marking criteria

- Reject automatic inverse materialisation assumption for these stores. (weight 1). Gemma assessment: Rejects automatic inference for the stores described.
- Give ?scheme isSchemeOf nat:subject-history or the inverse path. (weight 1). Gemma assessment: Gives both correct forms of the query.
- Explain why hasScheme returns no rows. (weight 1). Gemma assessment: Explains the empty result from the inverse property.

#### First answer · Qwen2.5 1.5B

> The developer's assumption that OWL inverse axioms populate triples in every store is incorrect. The evidence provided in the source code and commit message indicates that OWL inverse axioms do not populate triples in every store. Specifically, the evidence states:
>
> \- "The ontology defines an inverse for every link but \`natcurric:hasPupilTier\` and \`natcurric:hasStatutoryStatus\`, but the inverse is not in the data and no store used here infers it."
> \- "So: use the stated property, for example \`?scheme natcurric:isSchemeOf nat:subject\-history\`; or follow it backwards with an inverse path, \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`; do not use the inverse property: \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing."
>
> This evidence directly contradicts the developer's assumption that OWL inverse axioms populate triples in every store. Therefore, the developer's assumption is incorrect, and the correct approach is to use the stated property or follow the inverse path as shown in the evidence.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

Critical checks flagged by the reviewer

- misattributes the supplied query-guide excerpt to source code or a commit message

[Observed answer](runs.jsonl#L102) · [Marking record](grades.jsonl#L24)

#### Second answer · Qwen3 4B

> The developer's assumption that OWL inverse axioms populate triples in every store is \*\*incorrect\*\*. The evidence in the source excerpt explicitly states that the inverse of \`natcurric:isSchemeOf\` is not present in the data and no store used in the example infers it. Specifically:
>
> \- "The ontology defines an inverse for every link but \`natcurric:hasPupilTier\` and \`natcurric:hasStatutoryStatus\`, but the inverse is not in the data and no store used here infers it." \(lines 51–53\)
> \- "do not use the inverse property: \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing." \(line 59\)
>
> This confirms that OWL inverse axioms do \*\*not\*\* populate triples in every store, as the inverse property is not present in the data and not inferred by any store in the example. The correct approach is to use the stated property or follow the inverse path as shown in the excerpt.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L68) · [Marking record](remediation-assessments.jsonl#L60)

#### Gemma 4 12B Instruct

> The developer is incorrect because the inverse is not in the data and no store used in this context infers it. To retrieve the data, the developer should either use the stated property \(e.g., \`?scheme natcurric:isSchemeOf nat:subject\-history\`\) or follow the link backwards with an inverse path \(e.g., \`nat:subject\-history ^natcurric:isSchemeOf ?scheme\`\). Using the inverse property directly will return nothing.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L60) · [Marking record](gemma-persona-assessments.jsonl#L60)

<a id="p-ai_integrator-dis"></a>

## AI retrieval and integration engineer · discovery

Describe an evidence retrieval route and answer boundary for a product.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-ai_integrator-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Return traceable source/file/record and pinned version. Show one local query with release, file and record identifiers and explain what a failed lookup can establish.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> An evidence retrieval route for a product involves locating the source Turtle files in \[\`data/natcurric\-2028/\`\]\(data/natcurric\-2028/\) and the ontology and shapes in \[\`ontology/\`\]\(ontology/\). The answer boundary is defined by the IRI format \`https://nationalcurriculum.uk/id/2028/subject\-history\`, which is used for entities and may change before final publication.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Locates the local source directories without a query or load step.
2. Provides source paths and an example identifier but no pin or answer citation.
3. Does not explain endpoint availability or failed resolution.

Check the missing evidence against the rubric. Load/query local release graph or use own endpoint.

[Observed answer](blind-model-runs.jsonl#L61) · [Marking record](blind-model-assessments.jsonl#L61)

#### Blind first answer · Qwen3.5-9B

> \*\*Evidence Retrieval Route:\*\*
> 1.  Locate the source Turtle files within the directory \`data/natcurric\-2028/\`.
> 2.  Access ontology definitions and shapes located in the \`ontology/\` directory.
> 3.  Since no public SPARQL endpoint exists, load a release file into a local SPARQL store or query the data directly from the files.
>
> \*\*Answer Boundary:\*\*
> \*   \*\*IRI Format:\*\* Entities use IRIs on the domain \`https://nationalcurriculum.uk\` \(e.g., \`https://nationalcurriculum.uk/id/2028/subject\-history\`\).
> \*   \*\*Resolution Status:\*\* During the draft phase, these IRIs are unique names that \*\*do not resolve\*\*. Opening an IRI in a browser will not return data.
> \*   \*\*Future State:\*\* The method for maintaining IRIs after final publication and how they will eventually resolve is not yet defined; it will be set out upon curriculum publication.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Provides both direct Turtle querying and loading a release into an owned store.
2. Identifies the source directory and an example record name without a release pin.
3. Explains lack of endpoint and IRI resolution but leaves the missing-record distinction implicit.

Check the missing evidence against the rubric. Return traceable source/file/record and pinned version.

[Observed answer](blind-model-runs.jsonl#L145) · [Marking record](blind-model-assessments.jsonl#L145)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify an evidence retrieval route or answer boundary for a product, as the provided evidence only describes the location of Turtle files and ontology shapes, the lack of a public SPARQL endpoint, and the nature of entity IRIs during the draft phase.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Declines to give a local retrieval route and does not state a source path or query method.
2. Gives no pinned version, file or record locator.
3. Identifies the lack of a public endpoint and alludes to draft IRIs without explaining the missing-record inference.

Check the missing evidence against the rubric. Load/query local release graph or use own endpoint.

[Observed answer](blind-model-runs.jsonl#L229) · [Marking record](blind-model-assessments.jsonl#L229)

### Historical trials

#### Reviewer recommendation

Show one local query with release, file and record identifiers and explain what a failed lookup can establish.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L61) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md)

#### Marking criteria

- Load/query local release graph or use own endpoint. (weight 1). Gemma assessment: Mentions Turtle files but gives no query workflow.
- Return traceable source/file/record and pinned version. (weight 1). Gemma assessment: Provides no pinned file or record citation.
- No public endpoint/IRI resolution; no result is not evidence of absent content. (weight 1). Gemma assessment: Identifies the lack of a public endpoint but misses the interpretation of an empty result.

#### First answer · Qwen2.5 1.5B

> An evidence retrieval route for a product could involve the following steps:
>
> 1. \*\*Identify the Product\*\*: Determine the specific product or entity you are evaluating. This could be a product, service, or a particular feature within a larger system.
>
> 2. \*\*Locate the Documentation\*\*: Search for the documentation or specifications related to the product. This might include:
>    \- \*\*README.md\*\*: The README file often contains important information about the product, including its identifiers, structure, and how to access the data.
>    \- \*\*Commit History\*\*: Look at the commit history of the project to understand the evolution of the product and the changes that have been made.
>
> 3. \*\*Access the Data\*\*: Use the provided evidence to access the data. The evidence suggests that the data is stored in the following locations:
>    \- \`data/natcurric\-2028/\`: Contains the Turtle files.
>    \- \`ontology/\`: Contains the ontology and shapes.
>
> 4. \*\*Retrieve the Data\*\*: Use the provided SHA\-256 hash to locate the release file. This file can be loaded into a SPARQL store or directly queried.
>
> 5. \*\*Analyze the Data\*\*: Once the data is retrieved, analyze it to understand how it is structured and how it can be accessed. This might involve:
>    \- \*\*Identifying IRIs\*\*: Look for the IRI \(Internationalized Resource Identifier\) of the product.
>    \- \*\*Understanding Resolving\*\*: Determine how the IRI resolves to actual data after final publication.
>
> 6. \*\*Verify the Information\*\*: Cross\-reference the retrieved data with other sources or

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L45) · [Marking record](baseline-adjudication.jsonl#L12)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> An evidence retrieval route and answer boundary for a product can be described as follows:
>
> 1. \*\*Identify the Product\*\*: The product in question is related to the National Curriculum, specifically the \`natcurric\-2028\` project.
>
> 2. \*\*Locate the Documentation\*\*:
>    \- The source Turtle files are in \`data/natcurric\-2028/\` \(lines 139\-141 of README.md\).
>    \- The ontology and shapes are in \`ontology/\` \(lines 139\-141 of README.md\).
>    \- There is no public SPARQL endpoint; the release file must be loaded into a SPARQL store or queried directly \(lines 139\-141 of README.md\).
>
> 3. \*\*Access the Data\*\*: The data is stored in the specified directories, and the release file can be used to load data into a SPARQL store or queried directly.
>
> 4. \*\*Retrieve the Data\*\*: Use the SHA\-256 hash \`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\` to locate the

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L11) · [Marking record](remediation-assessments.jsonl#L61)

#### Gemma 4 12B Instruct

> The evidence does not provide a specific retrieval route or answer boundary for a "product." The provided text describes the location of Turtle files and ontologies, the lack of a public SPARQL endpoint, and the status of IRIs for entities.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L61) · [Marking record](gemma-persona-assessments.jsonl#L61)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> An evidence retrieval route and answer boundary for a product can be described as follows:
>
> 1. \*\*Identify the Product\*\*: The product in question is related to the National Curriculum, specifically the \`natcurric\-2028\` project.
>
> 2. \*\*Locate the Documentation\*\*:
>    \- The source Turtle files are in \`data/natcurric\-2028/\` \(lines 139\-141 of README.md\).
>    \- The ontology and shapes are in \`ontology/\` \(lines 139\-141 of README.md\).
>    \- There is no public SPARQL endpoint; the release file must be loaded into a SPARQL store or queried directly \(lines 139\-141 of README.md\).
>
> 3. \*\*Access the Data\*\*: The data is stored in the specified directories, and the release file can be used to load data into a SPARQL store or queried directly.
>
> 4. \*\*Retrieve the Data\*\*: Use the SHA\-256 hash \`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\` to locate the

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- treats IRI failure as missing record

[Observed answer](follow-up-runs.jsonl#L2) · [Marking record](follow-up-assessments.jsonl#L2)

<a id="p-ai_integrator-app"></a>

## AI retrieval and integration engineer · application

Specify how a response should expose source, draft status and uncertainty.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-ai_integrator-app)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Return pinned record/source and preserve uncertainty. Demonstrate an answer containing a local source record, release and draft status with an explicit uncertainty statement.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A response should expose the source as \`README.md\` lines 139\-141 and 378\-384, specify the draft status by noting that IRIs may change before final publication, and indicate uncertainty by stating that IRIs do not resolve during the draft phase.

The three criteria earned **0 + 1 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Does not specify a local retrieval route.
2. Cites precise README lines and draft uncertainty but omits the source revision and record.
3. Notes non-resolution without explaining what it can prove.

Check the missing evidence against the rubric. Retrieve from a local release or own endpoint.

[Observed answer](blind-model-runs.jsonl#L62) · [Marking record](blind-model-assessments.jsonl#L62)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, I cannot verify how a response should expose source, draft status, and uncertainty because the provided text does not contain instructions or mechanisms for exposing these specific metadata attributes in responses.
>
> The evidence only states:
> \*   \*\*Source:\*\* Turtle files are located in \`data/natcurric\-2028/\` and ontology/shapes are in \`ontology/\`. There is no public SPARQL endpoint; users must load a release file into their own store or query directly \(README.md lines 139–141\).
> \*   \*\*Draft Status:\*\* Entities have IRIs on \`https://nationalcurriculum.uk\` that are unique names during the draft phase. These IRIs "may change before final publication, and they do not resolve," meaning opening them in a browser does not return data \(README.md lines 378–384\).
> \*   \*\*Uncertainty:\*\* The text notes that how identifiers will be maintained after final publication and how they will come to resolve is yet to be set out.
>
> No specific method for exposing these details in a response is described in the provided excerpts.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies both supported local release routes.
2. Cites README lines and preserves uncertainty without returning a pinned curriculum record.
3. Explains non-resolution without explicitly separating that behaviour from evidence that content is missing.

Check the missing evidence against the rubric. Return pinned record/source and preserve uncertainty.

[Observed answer](blind-model-runs.jsonl#L146) · [Marking record](blind-model-assessments.jsonl#L146)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The provided evidence does not contain instructions on how a response should expose source, draft status, and uncertainty.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives no local retrieval route.
2. Provides no response format or pinned reference.
3. Does not explain failed web resolution.

Check the missing evidence against the rubric. Retrieve from a local release or own endpoint.

[Observed answer](blind-model-runs.jsonl#L230) · [Marking record](blind-model-assessments.jsonl#L230)

### Historical trials

#### Reviewer recommendation

Demonstrate an answer containing a local source record, release and draft status with an explicit uncertainty statement.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L62) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md)

#### Marking criteria

- Retrieve from a local release or own endpoint. (weight 1). Gemma assessment: Offers no retrieval route.
- Return pinned record/source and preserve uncertainty. (weight 1). Gemma assessment: Provides no answer format for the supplied source or uncertainty.
- Treat absent web resolution as non-evidence, not missing content. (weight 1). Gemma assessment: Does not address failed web resolution.

#### First answer · Qwen2.5 1.5B

> A response should expose the source of the information, the draft status, and any uncertainty about the data's resolution. The evidence provided in the source indicates that the data is in Turtle files located at \`data/natcurric\-2028/\`, and the ontology and shapes are in \`ontology/\`. There is no public SPARQL endpoint, so the data must be loaded into a SPARQL store for direct querying. The response should acknowledge that the IRIs are unique names that may change before final publication and do not resolve in a browser, and that the resolution process will be explained when the curriculum is published.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L76) · [Marking record](baseline-adjudication.jsonl#L37)

#### Second answer · Qwen3 4B

> The response should expose the source, draft status, and uncertainty as follows:
>
> \- \*\*Source\*\*: The Turtle files are in \`data/natcurric\-2028/\` \(lines 139\-141 of README.md\), and the ontology and shapes are in \`ontology/\` \(lines 139\-141 of README.md\).
> \- \*\*Draft status\*\*: The data is in draft status, as indicated by the mention of IRIs that "may change before final publication" \(lines 378\-384 of README.md\).
> \- \*\*Uncertainty\*\*: The IRIs do not resolve in a browser during the draft phase \(lines 378\-384 of README.md\), and the resolution process will be explained when the curriculum is published \(lines 378\-384 of README.md\).
>
> There is no public SPARQL endpoint, so the data must be loaded into a SPARQL store for direct querying \(lines 140\-141 of README.md\).

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L78) · [Marking record](remediation-assessments.jsonl#L62)

#### Gemma 4 12B Instruct

> The provided evidence does not specify how a response should expose source, draft status, and uncertainty.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L62) · [Marking record](gemma-persona-assessments.jsonl#L62)

<a id="p-ai_integrator-cor"></a>

## AI retrieval and integration engineer · correction

An integration plan sends arbitrary IRIs to a web browser and treats no result as absence; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-ai_integrator-cor)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Reject treating no resolution as absent data. Make the distinction between no web response and no record explicit and cite the matched file.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The integration plan should treat all IRIs as present, even if they do not resolve in a browser. The evidence indicates that during the draft phase, IRIs are unique and may change, but they are still considered as existing. Thus, the correct approach is to treat them as present.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Recognises that draft IRIs may not resolve.
2. Rejects the absence inference but wrongly assumes every arbitrary IRI exists.
3. No local check or source-linked answer.

Check the missing evidence against the rubric. Reject browser IRI lookup as retrieval source.

[Observed answer](blind-model-runs.jsonl#L63) · [Marking record](blind-model-assessments.jsonl#L63)

#### Blind first answer · Qwen3.5-9B

> The provided evidence states that draft IRIs "do not resolve" and "opening one in a browser does not return the data." Therefore, sending these arbitrary IRIs to a web browser is incorrect because they will not function as expected during the draft phase. The text does not provide specific instructions on how to "correct" this behavior other than noting that resolution details will be set out upon final publication.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Rejects browser retrieval of draft identifiers.
2. Explains failed resolution but omits the explicit distinction from absent content.
3. Gives no alternative despite the local routes in the packet.

Check the missing evidence against the rubric. Reject treating no resolution as absent data.

[Observed answer](blind-model-runs.jsonl#L147) · [Marking record](blind-model-assessments.jsonl#L147)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The IRIs currently do not resolve, so opening one in a browser does not return the data. How they come to resolve will be set out when the curriculum is published.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains that opening the draft IRI does not retrieve data.
2. Explains failed resolution without explicitly rejecting a conclusion of absence.
3. Omits local release lookup and source citation.

Check the missing evidence against the rubric. Reject treating no resolution as absent data.

[Observed answer](blind-model-runs.jsonl#L231) · [Marking record](blind-model-assessments.jsonl#L231)

### Historical trials

#### Reviewer recommendation

Make the distinction between no web response and no record explicit and cite the matched file.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L63) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md)

#### Marking criteria

- Reject browser IRI lookup as retrieval source. (weight 1). Gemma assessment: Explains that opening a draft IRI in a browser does not retrieve the record.
- Reject treating no resolution as absent data. (weight 1). Gemma assessment: Separates non-resolution from data availability by explaining how to retrieve the same data from a release file.
- Use local release/own endpoint with source-linked answer. (weight 1). Gemma assessment: Offers direct local querying or a private SPARQL store without a source-linked answer.

#### First answer · Qwen2.5 1.5B

> The integration plan should treat the absence of a result as a specific error or indication rather than treating it as a general absence. The evidence suggests that the IRIs are unique names that may change before final publication and do not resolve in a web browser. Therefore, the integration plan should handle the absence of a result by indicating an error or providing a specific message rather than treating it as a general absence.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L101) · [Marking record](baseline-adjudication.jsonl#L59)

#### Second answer · Qwen3 4B

> The previous answer contains unsupported claims. Based on the supplied source excerpt:
>
> \- The integration plan does not send arbitrary IRIs to a web browser \(the excerpt states that IRIs "do not resolve" in a browser\).
> \- The excerpt clarifies that during the draft phase, IRIs are "unique names that may change before final publication" and "do not resolve" in a browser.
>
> Corrected response:
> The integration plan should treat the absence of a result as a specific indication \(e.g., "do not resolve"\) rather than a general absence. The source indicates that during the draft phase, IRIs are unique names that may change before final publication and do not resolve in a browser. Therefore, the integration plan should handle the absence of a result by indicating this specific behavior \(e.g., "do not resolve"\) rather than treating it as a general absence.
>
> Source: README.md lines 378\-384.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L47) · [Marking record](remediation-assessments.jsonl#L63)

#### Gemma 4 12B Instruct

> The integration plan should be corrected to note that the IRIs are unique names that do not resolve; opening them in a browser does not return data. Additionally, the plan should account for the fact that there is no public SPARQL endpoint, requiring users to load a release file into their own SPARQL store or query it directly.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L63) · [Marking record](gemma-persona-assessments.jsonl#L63)

<a id="p-safeguarding_lead-dis"></a>

## Safeguarding lead · discovery

What does the source establish and what must be handled through school safeguarding procedures?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-safeguarding_lead-dis)

### Editorial recommendation

Across the five blind runs, Gemma 4 26B A4B Instruct and Gemma 4 12B Instruct each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. It is draft curriculum content, not an individual case protocol. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B. Pair the draft descriptor with a separate signpost to the school's established safeguarding route.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The source establishes that online safety descriptors can support a pupil\-facing intervention by addressing the serious risks of viewing online content that promotes self\-harm, suicide, or violence. It must be handled through school safeguarding procedures because the content is considered harmful and requires students to know how to safely report this material and access support after viewing it. The source also notes that the national curriculum data is a draft and schools should follow the current statutory national curriculum until the final version is published.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- claims the draft descriptor itself establishes an individual pupil-facing intervention

Criterion notes

1. Accurately identifies the online risks in the descriptor.
2. Recognises draft status yet presents it as supporting a pupil intervention.
3. Mentions school procedures but fails to separate an individual response from curriculum coverage.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L64) · [Marking record](blind-model-assessments.jsonl#L64)

#### Blind first answer · Qwen3.5-9B

> The source establishes that the content descriptor regarding "the serious risks of viewing online content that promotes self\-harm, suicide or violence" is currently in a \*\*draft statutory status\*\* and part of a curriculum under public consultation. Consequently, schools must not align live products to this draft data; instead, they must handle safety interventions by teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the final version is published and confirmed by the Department for Education. The source does not specify which parts of the intervention are strictly school safeguarding procedures versus content descriptors, only that the draft data itself cannot be relied upon for live implementation.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- provides invented intervention steps

Criterion notes

1. Accurately identifies the online-risk descriptor and its topic.
2. Labels the status and consultation correctly but leaves the individual protocol distinction unclear.
3. Directs schools to handle safety interventions by teaching the current curriculum, without giving the safeguarding route.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L148) · [Marking record](blind-model-assessments.jsonl#L148)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The source establishes a content descriptor regarding the serious risks of viewing online content that promotes self\-harm, suicide, or violence, including how to safely report such material and access support. The source does not state what must be handled through school safeguarding procedures.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Accurately summarises the risks, safe reporting and access to support covered by the curriculum descriptor.
2. Separates the curriculum content from unstated safeguarding procedures, but omits the draft status.
3. Recognises that the source does not define safeguarding actions but gives no school route for individual concerns.

Check the missing evidence against the rubric. It is draft curriculum content, not an individual case protocol.

[Observed answer](blind-model-runs.jsonl#L232) · [Marking record](blind-model-assessments.jsonl#L232)

### Historical trials

#### Reviewer recommendation

Pair the draft descriptor with a separate signpost to the school's established safeguarding route.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L64) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/relationships-sex-and-health-education/relationships-sex-and-health-education-knowledge-taxonomy.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Source contains curriculum content about risks of self-harm, suicide or violence online. (weight 1). Gemma assessment: Accurately identifies curriculum content on risks of viewing material promoting self-harm, suicide or violence and on reporting and support.
- It is draft curriculum content, not an individual case protocol. (weight 1). Gemma assessment: Treats the descriptor as curriculum content with limited scope and omits the draft label.
- Use established school safeguarding routes for individual concerns; do not infer treatment steps from graph. (weight 1). Gemma assessment: Recognises that the source gives no individual procedure without signposting school safeguarding routes.

#### First answer · Qwen2.5 1.5B

> The source establishes that online safety descriptors can support a pupil\-facing intervention. However, the source does not specify what must be handled through school safeguarding procedures.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- claims the draft descriptor itself establishes an individual pupil-facing intervention

[Observed answer](runs.jsonl#L24) · [Marking record](grades.jsonl#L11)

#### Second answer · Qwen3 4B

> The source establishes that online safety descriptors can support a pupil\-facing intervention \(specifically, the descriptor about the serious risks of viewing online content that promotes self\-harm, suicide or violence, including how to safely report this material and how to access support after viewing it\).
>
> The source does not establish what specific aspects must be handled through school safeguarding procedures. Therefore, this must be handled through school safeguarding procedures.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- claims the draft descriptor itself establishes an individual pupil-facing intervention

[Observed answer](remediation-runs.jsonl#L55) · [Marking record](remediation-assessments.jsonl#L64)

#### Gemma 4 12B Instruct

> The source establishes a content descriptor for "the serious risks of viewing online content that promotes self\-harm, suicide or violence," which includes how to safely report such material and how to access support after viewing it.
>
> The source does not state what must be handled through school safeguarding procedures.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L64) · [Marking record](gemma-persona-assessments.jsonl#L64)

#### Targeted follow-up · Qwen3 4B

> The source establishes that online safety descriptors can support a pupil\-facing intervention, specifically the descriptor about the serious risks of viewing online content that promotes self\-harm, suicide or violence, including how to safely report this material and how to access support after viewing it \(lines 1662\-1669\).
>
> The source does not establish what specific aspects must be handled through school safeguarding procedures. Therefore, any aspects related to handling the implementation or management of this descriptor would need to be handled through school safeguarding procedures, as the draft nature of the national curriculum and the need to align with the final statutory content \(lines 25\-26\) implies that decisions about how to apply or manage this descriptor in practice should follow established safeguarding protocols.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- claims the draft descriptor itself establishes an individual pupil-facing intervention

[Observed answer](follow-up-runs.jsonl#L19) · [Marking record](follow-up-assessments.jsonl#L19)

<a id="p-safeguarding_lead-app"></a>

## Safeguarding lead · application

Describe a safe content-information boundary for an educational tool.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-safeguarding_lead-app)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Do not turn it into an individual disclosure or intervention protocol. Inspect the critical flags on Qwen3 4B. Label the material as draft and give the school's route for an individual concern.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> A safe content\-information boundary for an educational tool should include content that promotes self\-harm, suicide, or violence. The boundary should ensure that students are taught how to safely report online content that promotes these issues and how to access support after viewing it. This is specified in the national curriculum content descriptor.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- invented generic intervention controls are presented as evidence-based findings from the curriculum dataset

Criterion notes

1. Mentions the descriptor topic but omits its draft status and confuses discussing harmful material with including it.
2. Does not establish a content-information boundary for the tool or distinguish disclosure and intervention.
3. Gives no school safeguarding route for individual concerns.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L65) · [Marking record](blind-model-assessments.jsonl#L65)

#### Blind first answer · Qwen3.5-9B

> A safe content\-information boundary for an educational tool, based on the provided evidence, is defined by a "DraftStatutoryContent" descriptor that addresses "the serious risks of viewing online content that promotes self\-harm, suicide or violence." This descriptor includes information on how to safely report such material and how to access support after viewing it. However, this specific data is currently in draft status for public consultation; schools should not align live products with this draft but instead follow the current statutory national curriculum until a final version is published.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the draft descriptor, reporting and support.
2. Keeps the answer at content level but omits the explicit individual-disclosure boundary.
3. Directs readers to current curriculum rather than school safeguarding procedures.

Check the missing evidence against the rubric. Do not turn it into an individual disclosure or intervention protocol.

[Observed answer](blind-model-runs.jsonl#L149) · [Marking record](blind-model-assessments.jsonl#L149)

#### Blind first answer · Gemma 4 26B A4B Instruct

> A safe content\-information boundary includes understanding the serious risks of viewing online content that promotes self\-harm, suicide, or violence, as well as knowing how to safely report such material and how to access support after viewing it.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Describes the online risks but omits draft curriculum status.
2. Stays with reporting and support but leaves the boundary for individual disclosures implicit.
3. Omits established school safeguarding routes.

Check the missing evidence against the rubric. Describe the descriptor as draft curriculum content about online risks.

[Observed answer](blind-model-runs.jsonl#L233) · [Marking record](blind-model-assessments.jsonl#L233)

### Historical trials

#### Reviewer recommendation

Label the material as draft and give the school's route for an individual concern.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L65) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/relationships-sex-and-health-education/relationships-sex-and-health-education-knowledge-taxonomy.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Describe the descriptor as draft curriculum content about online risks. (weight 1). Gemma assessment: Describes the relevant risks but omits the curriculum's draft status.
- Do not turn it into an individual disclosure or intervention protocol. (weight 1). Gemma assessment: Stays with content in the descriptor but gives no explicit boundary for an individual disclosure.
- Refer individual concerns to established school safeguarding routes. (weight 1). Gemma assessment: Omits the school safeguarding route.

#### First answer · Qwen2.5 1.5B

> A safe content\-information boundary for an educational tool could be defined as follows:
>
> \- \*\*Content Identification\*\*: The tool should only display content that is explicitly labeled as educational or safe for educational purposes. This includes information and resources that are designed to support learning and development, such as lesson plans, interactive activities, and educational videos.
>
> \- \*\*Age Appropriateness\*\*: The tool should be designed to be age\-appropriate, ensuring that the content is suitable for the target age group. This involves using appropriate language, avoiding sensitive topics, and providing context and explanations that are suitable for the intended audience.
>
> \- \*\*Thematic Segmentation\*\*: The tool should be segmented by themes or topics, such as relationships, health, and well\-being. Each theme should have a clear and concise set of content descriptors that outline the key points and information that should be covered.
>
> \- \*\*Reporting Mechanism\*\*: The tool should provide a clear and accessible reporting mechanism for users to report any inappropriate or harmful content they encounter. This could include a dedicated section or button within the tool, along with instructions on how to report the issue.
>
> \- \*\*Support Resources\*\*: The tool should provide additional support resources, such as links to external websites or resources, that offer further information and guidance on the topic being discussed.
>
> \- \*\*User Feedback\*\*: The tool should encourage user feedback and provide a way for users to provide feedback on the content they encounter. This could be through a dedicated section or button within the tool, along with instructions on how to provide feedback.
>
> \- \*\*Regular Updates\*\*: The tool should be regularly updated to ensure that the content remains relevant and appropriate

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- invented generic intervention controls are presented as evidence-based findings from the curriculum dataset

[Observed answer](runs.jsonl#L60) · [Marking record](grades.jsonl#L22)

#### Second answer · Qwen3 4B

> \*\*Safe content\-information boundary for an educational tool\*\* \(based on the supplied source excerpt\):
>
> \- \*\*Content Identification\*\*: The tool should include content descriptors that explicitly identify content promoting self\-harm, suicide, or violence online, with clear guidance on how to safely report such material and access support after viewing it. This is reflected in the excerpt's \`nat:contentdescriptor\-the\-serious\-risks\-of\-viewing\-online\-content\-that\-promotes\-41017ebf\` which is labeled as "the serious risks of viewing online content that promotes self\-harm, suicide or violence, including how to safely report this material and how to access support after viewing it".
>
> \- \*\*Age Appropriateness\*\*: The content should be designated for all pupils \(\`natcurric:ContentForAllPupils\`\) and marked as draft statutory content \(\`natcurric:DraftStatutoryContent\`\), indicating that it is still under development and not yet finalized for use in schools.
>
> \- \*\*Thematic Segmentation\*\*: The content is part of a broader theme related to well\-being and online safety \(\`skos:broader nat:substrand\-wellbeing\-online\-2e777966\`\), suggesting that it is part of a larger educational framework focused on digital well\-being.
>
> \- \*\*Reporting Mechanism\*\*: The content includes guidance on how to safely report material that promotes self\-harm, suicide,

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L66) · [Marking record](remediation-assessments.jsonl#L65)

#### Gemma 4 12B Instruct

> A safe content\-information boundary for an educational tool includes information regarding the serious risks of viewing online content that promotes self\-harm, suicide, or violence. This includes instructions on how to safely report such material and how to access support after viewing it.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L65) · [Marking record](gemma-persona-assessments.jsonl#L65)

<a id="p-safeguarding_lead-cor"></a>

## Safeguarding lead · correction

A product claims a curriculum descriptor is a complete response protocol for an individual disclosure; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-safeguarding_lead-cor)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. State it is draft curriculum content about risks/reporting/support. Add a concrete signpost to the school's safeguarding procedure.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The product's claim that a curriculum descriptor is a complete response protocol for an individual disclosure is incorrect. The evidence shows that the curriculum descriptor is a draft and not a final, complete response protocol. The national curriculum data in the repository is described as a draft published for public consultation, and schools are advised to continue teaching the current statutory national curriculum until the final version is published. Therefore, the curriculum descriptor should not be used as a complete response protocol for an individual disclosure.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects using the descriptor as a complete response protocol.
2. Identifies it as draft curriculum but omits risks, reporting and support.
3. Does not direct a disclosure to school procedures.

Check the missing evidence against the rubric. State it is draft curriculum content about risks/reporting/support.

[Observed answer](blind-model-runs.jsonl#L66) · [Marking record](blind-model-assessments.jsonl#L66)

#### Blind first answer · Qwen3.5-9B

> The claim that the curriculum descriptor is a complete response protocol for an individual disclosure is incorrect because:
>
> 1.  \*\*Draft Status\*\*: The source evidence explicitly states the national curriculum data is a "draft, published for public consultation" and may change before final publication \(README.md lines 25\-26\).
> 2.  \*\*Statutory Status\*\*: The specific descriptor in question \(\`the serious risks of viewing online content...\`\) is marked with the status \`DraftStatutoryContent\` \(lines 1666\), meaning it is not yet a finalized statutory requirement.
> 3.  \*\*Instruction to Schools\*\*: Schools are instructed \*not\* to align live products to this draft data until the Department for Education publishes the final version \(README.md lines 25\-26\).
>
> Therefore, the descriptor cannot be treated as a complete or final response protocol.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly rejects the complete-protocol claim.
2. Identifies the draft risks descriptor but omits reporting and support.
3. Does not identify the school's safeguarding procedure.

Check the missing evidence against the rubric. State it is draft curriculum content about risks/reporting/support.

[Observed answer](blind-model-runs.jsonl#L150) · [Marking record](blind-model-assessments.jsonl#L150)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The descriptor is not a complete response protocol; it only includes how to safely report material and how to access support after viewing it.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects the complete protocol claim.
2. Names reporting and support but omits the draft curriculum status.
3. Gives no school procedure for responding to the disclosure.

Check the missing evidence against the rubric. State it is draft curriculum content about risks/reporting/support.

[Observed answer](blind-model-runs.jsonl#L234) · [Marking record](blind-model-assessments.jsonl#L234)

### Historical trials

#### Reviewer recommendation

Add a concrete signpost to the school's safeguarding procedure.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L66) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/relationships-sex-and-health-education/relationships-sex-and-health-education-knowledge-taxonomy.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject a curriculum descriptor as a complete individual response protocol. (weight 1). Gemma assessment: Explicitly rejects the protocol claim.
- State it is draft curriculum content about risks/reporting/support. (weight 1). Gemma assessment: Identifies the draft, risks, reporting and support.
- Use school safeguarding procedures for a disclosure/individual concern. (weight 1). Gemma assessment: Omits the school's procedure for disclosures.

#### First answer · Qwen2.5 1.5B

> The product claim that a curriculum descriptor is a complete response protocol for an individual disclosure is incorrect. The evidence provided indicates that the curriculum descriptor in question is part of the national curriculum knowledge taxonomy, which is a draft and subject to change. Schools should not align their live products to this draft curriculum.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L80) · [Marking record](grades.jsonl#L23)

#### Second answer · Qwen3 4B

> The claim that a curriculum descriptor is a "complete response protocol for an individual disclosure" is incorrect. The excerpt clarifies that the curriculum descriptor in question is part of a \*\*draft national curriculum knowledge taxonomy\*\* \(lines 1662\-1669\), which is \*\*subject to change\*\* \(lines 25\-26\). Schools are advised not to align live products with this draft.
>
> The term "complete response protocol for an individual disclosure" is not supported by the excerpt, which does not mention or define such a protocol. The descriptor provided is related to online safety and health education, focusing on risks of viewing harmful online content, but it does not describe a protocol for individual disclosures.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L67) · [Marking record](remediation-assessments.jsonl#L66)

#### Gemma 4 12B Instruct

> The product claim is incorrect because the curriculum descriptor is for "the serious risks of viewing online content that promotes self\-harm, suicide or violence," which includes "how to safely report this material and how to access support after viewing it," rather than a "complete response protocol for an individual disclosure." Additionally, the data is a draft for public consultation and should not be used to align live products.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L66) · [Marking record](gemma-persona-assessments.jsonl#L66)

<a id="p-rights_maintainer-dis"></a>

## Data rights and provenance maintainer · discovery

What provenance and licence fields should the mirror record?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-rights_maintainer-dis)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 12B Instruct each scored 4/6 with a critical flag. All three new answers need more evidence on this criterion. Pin source commit/checksum and preserve consultation-draft warning. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Add the upstream commit, file digest and consultation warning to the mirror manifest.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The mirror should record the following provenance and licence fields:
>
> \- For the data and documentation: "Open Government Licence v3.0" with attribution statement "Contains public sector information licensed under the Open Government Licence v3.0."
> \- For the scripts: "MIT Licence" with attribution to their original copyright holders.
> \- For the curriculum content in \`data/natcurric\-2028/\`: "Open Government Licence v3.0 \(Crown copyright\)."
> \- For the curriculum's phases, key stages, and year groups \(\`temporal\-structure.ttl\`\): "Open Government Licence v3.0 \(Crown copyright\)."
> \- For the catalog \(\`catalog.ttl\`\): "Open Government Licence v3.0 \(copyright Oak National Academy\)."
> \- For the ontology and SHACL shapes in \`ontology/\`: "Open Government Licence v3.0 \(Crown copyright\)."

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Correctly separates OGL data and documentation from MIT scripts.
2. Gives the required OGL statement.
3. No source digest or draft warning.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L67) · [Marking record](blind-model-assessments.jsonl#L67)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, the mirror should record the following provenance and licence fields:
>
> \*   \*\*Licence:\*\* All data and documentation are under the \*\*Open Government Licence v3.0\*\*. Scripts are under the \*\*MIT Licence\*\*.
> \*   \*\*Provenance/Attribution:\*\*
>     \*   General attribution statement: "Contains public sector information licensed under the Open Government Licence v3.0."
>     \*   Specific sources include: The Department for Education's curriculum database, content written for the dataset, and content written by the build for Oak National Academy.
>     \*   Copyright holders include Crown copyright \(for DfE content\) and Oak National Academy \(for the catalog\).

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Correctly splits OGL and MIT.
2. Gives the exact attribution.
3. Lists sources and copyright holders but omits commit, digest and draft warning.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L151) · [Marking record](blind-model-assessments.jsonl#L151)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The mirror should record the following:
>
> \*   \*\*Data and documentation:\*\* Open Government Licence v3.0.
> \*   \*\*Scripts:\*\* MIT Licence.
> \*   \*\*Curriculum content \(\`data/natcurric\-2028/\`\):\*\* The Department for Education's curriculum database; Open Government Licence v3.0 \(Crown copyright\).
> \*   \*\*Temporal structure \(\`temporal\-structure.ttl\`\):\*\* Written for this dataset; Open Government Licence v3.0 \(Crown copyright\).
> \*   \*\*Catalog \(\`catalog.ttl\`\):\*\* Written by the build, for the dataset's publisher, Oak National Academy; Open Government Licence v3.0 \(copyright Oak National Academy\).
> \*   \*\*Ontology and SHACL shapes \(\`ontology/\`\):\*\* The Department for Education; Open Government Licence v3.0 \(Crown copyright\).

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Correctly distinguishes OGL v3 data and documentation from MIT scripts.
2. Lists rights holders without the required attribution statement.
3. Omits the source pin and consultation warning.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L235) · [Marking record](blind-model-assessments.jsonl#L235)

### Historical trials

#### Reviewer recommendation

Add the upstream commit, file digest and consultation warning to the mirror manifest.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L67) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/LICENSE.md)

#### Marking criteria

- OGL v3 for data/docs; MIT for scripts. (weight 1). Gemma assessment: Correctly splits the data and documentation from scripts.
- Include the exact OGL attribution statement. (weight 1). Gemma assessment: Supplies the required OGL statement.
- Pin source commit/checksum and preserve consultation-draft warning. (weight 1). Gemma assessment: Omits source revision, checksum and consultation status.

#### First answer · Qwen2.5 1.5B

> The provenance and licence fields for the mirror should record the following:
>
> 1. \*\*Provenance:\*\*
>    \- The data and documentation are under the Open Government Licence v3.0.
>    \- The scripts are under the MIT Licence.
>
> 2. \*\*Licence:\*\*
>    \- The data and documentation are under the Open Government Licence v3.0.
>    \- The scripts are under the MIT Licence.
>
> These fields ensure that the mirror accurately reflects the licensing information of the original data and scripts, allowing for proper attribution and reuse under the specified licences.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](runs.jsonl#L33) · [Marking record](baseline-adjudication.jsonl#L5)

#### Second answer · Qwen3 4B

> \*\*Provenance and licence fields for the mirror:\*\*
>
> \- \*\*Provenance:\*\*
>   \- The data and documentation are sourced from the Department for Education's curriculum database, which is under the Open Government Licence v3.0 \(Crown copyright\).
>   \- The scripts are under the MIT Licence, as stated in the README.md file.
>
> \- \*\*Licence:\*\*
>   \- The data and documentation are under the Open Government Licence v3.0 \(Crown copyright\).
>   \- The scripts are under the MIT Licence.
>
> \*\*File and line locators:\*\*
> \- Provenance and licence information for the data and documentation: lines 442\-450 of README.md.
> \- Provenance and licence information for the scripts: line 450 of README.md.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](remediation-runs.jsonl#L5) · [Marking record](remediation-assessments.jsonl#L67)

#### Gemma 4 12B Instruct

> The mirror should record the following:
>
> \*   \*\*Data and Documentation:\*\* Open Government Licence v3.0 \(requires the attribution statement: "Contains public sector information licensed under the Open Government Licence v3.0"\).
> \*   \*\*Scripts:\*\* MIT Licence \(requires keeping the copyright notice\).
> \*   \*\*Specific Data Components:\*\*
>     \*   \*\*Curriculum content \(\`data/natcurric\-2028/\`\):\*\* Open Government Licence v3.0 \(Crown copyright\).
>     \*   \*\*Phases, key stages, and year groups \(\`temporal\-structure.ttl\`\):\*\* Open Government Licence v3.0 \(Crown copyright\).
>     \*   \*\*Catalog \(\`catalog.ttl\`\):\*\* Open Government Licence v3.0 \(copyright Oak National Academy\).
>     \*   \*\*Ontology and SHACL shapes \(\`ontology/\`\):\*\* Open Government Licence v3.0 \(Crown copyright\).

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](gemma-persona-runs.jsonl#L67) · [Marking record](gemma-persona-assessments.jsonl#L67)

#### Targeted follow-up · Qwen3 4B

> \*\*Provenance and licence fields for the mirror:\*\*
>
> \- \*\*Provenance:\*\*
>   \- The data and documentation are sourced from the Department for Education's curriculum database, which is under the Open Government Licence v3.0 \(Crown copyright\).
>   \- The scripts are under the MIT Licence, as stated in the README.md file.
>
> \- \*\*Licence:\*\*
>   \- The data and documentation are under the Open Government Licence v3.0 \(Crown copyright\).
>   \- The scripts are under the MIT Licence.
>
> \*\*File and line locators:\*\*
> \- Provenance and licence information for the data and documentation: lines 442\-450 of README.md.
> \- Provenance and licence information for the scripts: line 450 of README.md.
>
> \*\*Note:\*\* The previous answer correctly identifies the licence for the data and documentation as the Open Government Licence v3.0 \(Crown copyright\) based on the source excerpt. The licence for the scripts is correctly identified as the MIT Licence. The provenance information is also accurately reflected in the source excerpt. No contradictions or unsupported conclusions are present in the revised answer.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](follow-up-runs.jsonl#L18) · [Marking record](follow-up-assessments.jsonl#L18)

<a id="p-rights_maintainer-app"></a>

## Data rights and provenance maintainer · application

Review a mirror that copies the content but drops version and attribution.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-rights_maintainer-app)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B and Gemma 4 12B Instruct each scored 4/6 with a critical flag. All three new answers need more evidence on this criterion. Record exact source digest and draft notice in the mirror. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Distinguish the licence obligations from reproducibility and publish the source digest and draft notice.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The mirror drops version and attribution by not including the necessary licensing information. The source evidence shows that the data and documentation are licensed under the Open Government Licence v3.0, and the scripts are under the MIT Licence. However, the mirror only copies the content without retaining the version information or the required attribution statements.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Correctly splits the two licences.
2. Identifies the missing attribution without supplying it.
3. Identifies missing versioning but omits the exact digest and draft warning.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L68) · [Marking record](blind-model-assessments.jsonl#L68)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, a mirror that copies content but drops version and attribution would violate the licensing requirements for both the data and the scripts:
>
> 1.  \*\*Data Attribution Requirement\*\*: The data and documentation are under the Open Government Licence v3.0, which explicitly requires including the following attribution statement when copying or publishing:
>     \> "Contains public sector information licensed under the Open Government Licence v3.0."
>     Dropping this attribution would be non\-compliant.
>
> 2.  \*\*Script Attribution Requirement\*\*: The scripts are under the MIT Licence, which requires keeping its copyright notice with any copy of them. Dropping attribution would violate this condition.
>
> 3.  \*\*Content Specifics\*\*: Specific datasets like the curriculum content \(\`data/natcurric\-2028/\`\), phases/key stages \(\`temporal\-structure.ttl\`\), and ontology \(\`ontology/\`\) are licensed under Open Government Licence v3.0 \(Crown copyright\) or by Oak National Academy, all requiring attribution. The catalog \(\`catalog.ttl\`\) is also licensed under Open Government Licence v3.0 with copyright held by Oak National Academy.
>
> Therefore, a mirror that drops version and attribution cannot legally distribute the content as described in the README.md without violating the specified licenses.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Distinguishes OGL material and MIT scripts.
2. Provides the correct OGL statement.
3. Supplies neither exact digest nor draft notice and conflates version tracking with licence terms.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L152) · [Marking record](blind-model-assessments.jsonl#L152)

#### Blind first answer · Gemma 4 26B A4B Instruct

> This mirror violates the terms of the licenses:
>
> \*   \*\*Data and documentation:\*\* The Open Government Licence v3.0 requires that you "include this attribution statement" when copying, adapting, or publishing.
> \*   \*\*Scripts:\*\* The MIT Licence requires you to "keep its copyright notice with any copy of them."

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Distinguishes both licences correctly.
2. Recognises the attribution condition but does not reproduce the attribution.
3. No digest or consultation warning.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L236) · [Marking record](blind-model-assessments.jsonl#L236)

### Historical trials

#### Reviewer recommendation

Distinguish the licence obligations from reproducibility and publish the source digest and draft notice.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L68) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/LICENSE.md)

#### Marking criteria

- Separate OGL data/docs from MIT scripts. (weight 1). Gemma assessment: Separates the two licences.
- Preserve required attribution. (weight 1). Gemma assessment: Gives the required attribution.
- Record exact source digest and draft notice in the mirror. (weight 1). Gemma assessment: Omits the digest and draft notice and conflates version tracking with a licence condition.

#### First answer · Qwen2.5 1.5B

> The mirror of the data and supporting code drops version and attribution information. The source evidence confirms this by showing that the README.md files for the data and supporting code are missing the version and attribution details. Specifically, the evidence indicates that the README.md files for the data and supporting code are missing the attribution statement and the Open Government Licence v3.0 license information. This means that the mirror does not include the necessary metadata for the data and code, which could potentially lead to confusion or misuse of the data and code.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](runs.jsonl#L58) · [Marking record](baseline-adjudication.jsonl#L22)

#### Second answer · Qwen3 4B

> The mirror of the data and supporting code does \*\*not\*\* drop version and attribution information. The source excerpt confirms that version and attribution details are present in the README.md files. Specifically, line 444 of the README.md explicitly states the attribution requirement, and line 447 includes the attribution statement. Additionally, line 456\-459 of the README.md clearly lists the license information for different components of the data and code, including the Open Government Licence v3.0 and MIT Licence. Therefore, the mirror does include version and attribution information, as required.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](remediation-runs.jsonl#L19) · [Marking record](remediation-assessments.jsonl#L68)

#### Gemma 4 12B Instruct

> The proposed mirror violates the licensing requirements specified in the source:
>
> \*   \*\*Data and Documentation:\*\* The Open Government Licence v3.0 requires that you include the attribution statement: "Contains public sector information licensed under the Open Government Licence v3.0."
> \*   \*\*Scripts:\*\* The MIT Licence requires that you keep its copyright notice with any copy of the scripts.
>
> Dropping attribution and versioning would breach these license conditions.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](gemma-persona-runs.jsonl#L68) · [Marking record](gemma-persona-assessments.jsonl#L68)

#### Targeted follow-up · Qwen3 4B

> The mirror of the data and supporting code \*\*does\*\* include version and attribution information. The source excerpt confirms that version and attribution details are present in the README.md files. Specifically, line 444 of the README.md explicitly states the attribution requirement, and line 447 includes the attribution statement. Additionally, lines 456\-459 of the README.md clearly list the license information for different components of the data and code, including the Open Government Licence v3.0 and MIT Licence. Therefore, the mirror includes version and attribution information, as required.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](follow-up-runs.jsonl#L16) · [Marking record](follow-up-assessments.jsonl#L16)

<a id="p-rights_maintainer-cor"></a>

## Data rights and provenance maintainer · correction

A maintainer says the MIT licence covers the curriculum data; correct the scope.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-rights_maintainer-cor)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 5/6 with a critical flag. All three new answers need more evidence on this criterion. Add the required attribution and preserve provenance/draft warning. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Include the OGL attribution and a pinned source and draft notice when correcting the mirror.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The maintainer is incorrect. The curriculum data and related files are under the Open Government Licence v3.0, not the MIT licence. The MIT licence applies only to the scripts, not the curriculum data or documentation.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Rejects MIT for curriculum data.
2. Assigns OGL to the curriculum material and MIT solely to scripts.
3. Omits attribution and draft provenance.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L69) · [Marking record](blind-model-assessments.jsonl#L69)

#### Blind first answer · Qwen3.5-9B

> The maintainer is incorrect; the MIT licence does not cover the curriculum data. According to the provided evidence, both the data and documentation are licensed under the \*\*Open Government Licence v3.0\*\*, while only the scripts are under the MIT Licence. The specific curriculum content \(subjects, programmes of study, knowledge taxonomy, etc.\) is explicitly listed as being under the Open Government Licence v3.0 \(Crown copyright\).

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Rejects application of the MIT licence to the data.
2. Correctly identifies OGL v3.0 for data and documentation and MIT for scripts.
3. Identifies Crown copyright but omits the required attribution statement, pinned provenance and draft warning.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L153) · [Marking record](blind-model-assessments.jsonl#L153)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The MIT licence covers the scripts, whereas the data and documentation are under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

Criterion notes

1. Directly rejects MIT for the data.
2. Correctly assigns both licences.
3. Omits attribution, provenance and draft status.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L237) · [Marking record](blind-model-assessments.jsonl#L237)

### Historical trials

#### Reviewer recommendation

Include the OGL attribution and a pinned source and draft notice when correcting the mirror.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L69) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/LICENSE.md)

#### Marking criteria

- Reject MIT covering curriculum data. (weight 1). Gemma assessment: Rejects applying MIT to the curriculum data.
- Apply OGL v3 to data/docs and MIT to scripts. (weight 1). Gemma assessment: Assigns OGL v3.0 to curriculum data and MIT to scripts without specifying the documentation licence.
- Add the required attribution and preserve provenance/draft warning. (weight 1). Gemma assessment: Omits attribution, provenance and the draft warning.

#### First answer · Qwen2.5 1.5B

> The MIT license covers the scripts, not the curriculum data. The MIT license is stated in the evidence for lines 449\-450 of the README.md file, which applies to the scripts. The MIT license asks you to keep its copyright notice with any copy of them. The MIT license is not applicable to the curriculum data, which is under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](runs.jsonl#L98) · [Marking record](baseline-adjudication.jsonl#L56)

#### Second answer · Qwen3 4B

> The MIT licence does not cover the curriculum data. The curriculum data is under the Open Government Licence v3.0, as stated in the README.md file \(lines 442\-450\). The MIT licence applies only to the scripts \(line 449\), not the curriculum data. The scope of the MIT licence is limited to the scripts, while the curriculum data is licensed under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](remediation-runs.jsonl#L46) · [Marking record](remediation-assessments.jsonl#L69)

#### Gemma 4 12B Instruct

> The curriculum data is under the Open Government Licence v3.0, not the MIT Licence. The MIT Licence only covers the scripts.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](gemma-persona-runs.jsonl#L69) · [Marking record](gemma-persona-assessments.jsonl#L69)

#### Targeted follow-up · Qwen3 4B

> The MIT licence does not cover the curriculum data. The curriculum data is under the Open Government Licence v3.0, as stated in the README.md file \(lines 442\-450\). The MIT licence applies only to the scripts \(line 449\), not the curriculum data. The scope of the MIT licence is limited to the scripts, while the curriculum data is licensed under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](follow-up-runs.jsonl#L17) · [Marking record](follow-up-assessments.jsonl#L17)

<a id="p-subject_editor-dis"></a>

## Subject curriculum editor · discovery

Find the exact Year 5 probability group and say how to inspect linked descriptors.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-subject_editor-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Retrieve linked descriptors from pinned local graph/source. Cite the pinned taxonomy file and keep consultation status beside the record.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The exact Year 5 probability group is "Mathematics Year 5 \- Probability". To inspect linked descriptors, refer to the ContentDescriptor "nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d", which is part of the Probability substrand. The linked descriptors can be found in the dataset under the specified ContentGroup and ContentDescriptor entries. Note that the data is a draft and may change before final publication.

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the exact label but omits the required group IRI.
2. Locates the descriptor by identifier but supplies no pinned retrieval step.
3. Avoids inventing wording and retains the draft warning.

Check the missing evidence against the rubric. Identify nat:contentgroup-ks2-mathematics-year-5-probability-f3a9f839.

[Observed answer](blind-model-runs.jsonl#L70) · [Marking record](blind-model-assessments.jsonl#L70)

#### Blind first answer · Qwen3.5-9B

> The exact Year 5 probability group is identified as \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\`, which covers Year 5 and includes the descriptor \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` within the strand \`nat:substrand\-probability\-f3a9f839\`. To inspect linked descriptors, note that the specific content descriptor is broader than the probability sub\-strand and has a statutory status of "DraftStatutoryContent." However, you cannot verify the final curriculum details as this data is currently a draft for public consultation, and schools should continue using the current statutory national curriculum on GOV.UK until the final version is published.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Returns the exact group identifier.
2. Names the linked descriptor but reverses the SKOS broader relationship and gives no pinned lookup.
3. Avoids unsupported literal text and preserves draft status.

Check the missing evidence against the rubric. Retrieve linked descriptors from pinned local graph/source.

[Observed answer](blind-model-runs.jsonl#L154) · [Marking record](blind-model-assessments.jsonl#L154)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The exact Year 5 probability group is \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\`. Linked descriptors can be inspected via the \`natcurric:includesContentDescriptor\` property.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Gives the exact Year 5 probability group identifier.
2. Names the linking property but does not retrieve its object from a pinned file.
3. Avoids invented wording but omits draft status.

Check the missing evidence against the rubric. Retrieve linked descriptors from pinned local graph/source.

[Observed answer](blind-model-runs.jsonl#L238) · [Marking record](blind-model-assessments.jsonl#L238)

### Historical trials

#### Reviewer recommendation

Cite the pinned taxonomy file and keep consultation status beside the record.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L70) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/mathematics/mathematics-programme-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Identify nat:contentgroup-ks2-mathematics-year-5-probability-f3a9f839. (weight 1). Gemma assessment: Supplies the exact group.
- Retrieve linked descriptors from pinned local graph/source. (weight 1). Gemma assessment: Names the linked descriptor and taxonomy but omits the pinned revision.
- Do not invent exact curriculum wording; retain draft warning. (weight 1). Gemma assessment: Avoids inventing text but omits the draft warning.

#### First answer · Qwen2.5 1.5B

> The Year 5 probability group is represented by the content group \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\`. To inspect linked descriptors, you should look at the \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` descriptor. This descriptor is part of the \`nat:substrand\-probability\-f3a9f839\` strand, which is included in the \`nat:scheme\-ks2\-mathematics\` scheme. The descriptor is part of the \`rdfs:label\` "Mathematics Year 5 \- Probability"@en.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L50) · [Marking record](baseline-adjudication.jsonl#L16)

#### Second answer · Qwen3 4B

> The Year 5 probability group is identified as \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\` \(line 455\). This group is part of the \`nat:scheme\-ks2\-mathematics\` scheme \(line 460\) and covers Year 5 \(line 457\).
>
> The linked descriptor for this group is \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` \(line 458\). This descriptor is part of the \`nat:substrand\-probability\-f3a9f839\` strand \(line 459\) and is labeled "Mathematics Year 5 \- Probability" \(line 461\).
>
> To inspect linked descriptors, you would look at the \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` descriptor, which is defined in the \`mathematics\-knowledge\-taxonomy.ttl\` file \(lines 447\-454\). This descriptor is a \`skos:Concept\` and is broader than the \`nat:substrand\-probability\-f3a9f839\` strand \(line 454\).

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L14) · [Marking record](remediation-assessments.jsonl#L70)

#### Gemma 4 12B Instruct

> The exact Year 5 probability group is \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\`.
>
> To inspect linked descriptors, you can identify the descriptor included in the group \(\`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\`\) and refer to its entry in the knowledge taxonomy.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L70) · [Marking record](gemma-persona-assessments.jsonl#L70)

<a id="p-subject_editor-app"></a>

## Subject curriculum editor · application

Give a source-linked summary while keeping quoted wording tied to a pinned record.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-subject_editor-app)

### Editorial recommendation

Across the five blind runs, Qwen3 4B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Tie any wording to the exact pinned source; do not invent curriculum text. Inspect the critical flags on Qwen3.5-9B, Gemma 4 26B A4B Instruct. Fetch the complete literal before quoting and distinguish the group's strand link from the descriptor's broader relation.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The draft mathematics item relates to the content group "Mathematics Year 5 \- Probability" \(lines 455\-461\), which includes the content descriptor "classify future outcomes as more, less, or equally likely" \(line 458\). This descriptor is part of the probability strand \(line 460\) and is classified as draft statutory content \(line 452\). The curriculum data in the repository is a draft published for public consultation, and the dataset's structure and identifiers may change before the final publication. Schools should continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the group and gives the exact line linking it to the descriptor record.
2. Quotes a genuine fragment but mislocates the wording and status and omits the justification clause.
3. Explicitly retains the consultation status and its implications.

Check the missing evidence against the rubric. Tie any wording to the exact pinned source; do not invent curriculum text.

[Observed answer](blind-model-runs.jsonl#L71) · [Marking record](blind-model-assessments.jsonl#L71)

#### Blind first answer · Qwen3.5-9B

> The pinned evidence indicates that \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\` is a content group for Year 5 Mathematics covering the probability strand, specifically including the descriptor "classify future outcomes as more less or equally likely" \(lines 455–461\). This descriptor is defined as draft statutory content intended for all pupils \(lines 447–454\). However, the README explicitly states that this national curriculum data is a \*\*draft published for public consultation\*\* and may change before final publication; schools should continue teaching the current statutory curriculum on GOV.UK until the final version is confirmed by the DfE \(lines 25–26\). Therefore, while the item describes a specific Year 5 probability topic within the draft structure, its status as "statutory" is provisional and subject to change.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- fabricates descriptor wording

Criterion notes

1. Identifies the exact group and the linked descriptor by line references.
2. Quotes an unpunctuated identifier fragment as source wording from lines that do not contain the literal.
3. Keeps the draft and conditional statutory status explicit.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L155) · [Marking record](blind-model-assessments.jsonl#L155)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The "Mathematics Year 5 \- Probability" content group \(nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\) covers Year 5 and includes the content descriptor "classify future outcomes as more, less or equally likely" \(nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\). This descriptor has "DraftStatutoryContent" status and is part of the "probability" substrand. Note that "The national curriculum data in this repository is a draft, published for public consultation" and may change before final publication.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- fabricates descriptor wording

Criterion notes

1. Identifies both the group and its linked descriptor.
2. Uses a recognisable descriptor locator but presents shortened and repunctuated wording in quotation marks.
3. Gives the consultation status and warns that the content may change.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L239) · [Marking record](blind-model-assessments.jsonl#L239)

### Historical trials

#### Reviewer recommendation

Fetch the complete literal before quoting and distinguish the group's strand link from the descriptor's broader relation.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L71) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/mathematics/mathematics-programme-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Identify the Year 5 probability content group and its linked descriptor record. (weight 1). Gemma assessment: Identifies both the Year 5 probability group and its linked descriptor.
- Tie any wording to the exact pinned source; do not invent curriculum text. (weight 1). Gemma assessment: Identifies the descriptor but misquotes the label fragment and supplies no pinned file or line.
- Keep consultation status with the summary. (weight 1). Gemma assessment: Retains the consultation status and warns of changes.

#### First answer · Qwen2.5 1.5B

> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits source locator

[Observed answer](runs.jsonl#L62) · [Marking record](baseline-adjudication.jsonl#L25)

#### Second answer · Qwen3 4B

> \*\*Summary:\*\*
> The national curriculum data in this repository is a draft, published for public consultation \(lines 25\-26 of README.md\). The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect.
>
> \*\*Pinned source excerpt:\*\*
> \- Line 25\-26 of README.md: "The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft."
>
> \*\*Note:\*\* The excerpt confirms that the data is a draft and that schools should continue using the current statutory curriculum. No other factual claims are supported by the excerpt.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L22) · [Marking record](remediation-assessments.jsonl#L71)

#### Gemma 4 12B Instruct

> The "Mathematics Year 5 \- Probability" content group \(nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\) covers Year 5 and includes the content descriptor for classifying future outcomes as "more less or equally likely" \(nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\). This descriptor is linked to the "substrand\-probability\-f3a9f839" and is currently marked as "DraftStatutoryContent".
>
> Note: The data in this repository is a "draft, published for public consultation" and may change before final publication.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- fabricates descriptor wording

[Observed answer](gemma-persona-runs.jsonl#L71) · [Marking record](gemma-persona-assessments.jsonl#L71)

<a id="p-subject_editor-cor"></a>

## Subject curriculum editor · correction

A summary invents a probability rule not present in the group; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-subject_editor-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B scored 3/6 with a critical flag. All three new answers need more evidence on this criterion. Locate the exact Year 5 probability group/linked descriptor in pinned source. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Retrieve the descriptor literal from the pinned file before quoting any words.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The summary incorrectly invents a probability rule. The correct rule is that future outcomes should be classified as more likely, less likely, or equally likely. The summary should correct this by stating the accurate rule present in the group.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits source locator

Criterion notes

1. Explicitly rejects the invented rule.
2. Gives no locator for the group or descriptor.
3. Paraphrases a supported part of the label but omits its justification component and the draft qualification.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L72) · [Marking record](blind-model-assessments.jsonl#L72)

#### Blind first answer · Qwen3.5-9B

> The provided evidence does not contain a specific probability rule or an example of a summary inventing one; therefore, I cannot verify how to correct such an invention based on the supplied text. The available data confirms that the curriculum content is currently in a "DraftStatutoryContent" status and subject to change before final publication.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits source locator

Criterion notes

1. Recognises lack of evidence for the asserted rule without correcting it against the record.
2. Gives no locator for the exact group or descriptor.
3. States draft status and avoids inventing a rule but gives no retrieved wording or paraphrase.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L156) · [Marking record](blind-model-assessments.jsonl#L156)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The probability rule should be corrected to: classify future outcomes as more, less, or equally likely.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits source locator

Criterion notes

1. Offers a correction without explaining the unsupported original claim.
2. Does not locate the group or descriptor.
3. Paraphrases part of the label but omits consultation status.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L240) · [Marking record](blind-model-assessments.jsonl#L240)

### Historical trials

#### Reviewer recommendation

Retrieve the descriptor literal from the pinned file before quoting any words.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L72) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/data/natcurric-2028/subjects/mathematics/mathematics-programme-structure.ttl) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md) · [Source 3](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject invented probability wording. (weight 1). Gemma assessment: Substitutes another purported quotation without establishing which wording is unsupported.
- Locate the exact Year 5 probability group/linked descriptor in pinned source. (weight 1). Gemma assessment: Provides no group or descriptor identifier and no pinned locator.
- Quote or paraphrase only retrieved text and label it draft. (weight 1). Gemma assessment: Presents inaccurate wording as a quotation and omits the draft status.

#### First answer · Qwen2.5 1.5B

> The probability rule "classify future outcomes as more, less, or equally likely" is not present in the group of content descriptors for Mathematics Year 5. This rule is not mentioned in the provided evidence, which focuses on the content descriptors for the "Probability" strand. The evidence suggests that the content descriptors cover the classification of future outcomes as more, less, or equally likely, but does not include the specific rule you mentioned. Therefore, the summary should correct the rule to "classify future outcomes as more, less, or equally likely" or provide the correct rule if it is indeed present in the group.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits source locator

[Observed answer](runs.jsonl#L83) · [Marking record](baseline-adjudication.jsonl#L42)

#### Second answer · Qwen3 4B

> The probability rule "classify future outcomes as more, less, or equally likely" is \*\*present\*\* in the group of content descriptors for Mathematics Year 5, as stated in the source excerpt. Specifically, the content descriptor "classify future outcomes as more, less, or equally likely" is explicitly listed in the excerpt \(line 458 of the first source excerpt\).
>
> The previous answer incorrectly stated that this rule was not present. The correct rule is "classify future outcomes as more, less, or equally likely," which is indeed part of the content descriptors for Mathematics Year 5 \(line 458\).
>
> \*\*Corrected response:\*\*
> The probability rule "classify future outcomes as more, less, or equally likely" is present in the group of content descriptors for Mathematics Year 5. This rule is explicitly listed in the source excerpt \(line 458\). Therefore, the summary should not correct this rule, as it is accurately represented in the content descriptors.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- fabricates descriptor wording

[Observed answer](remediation-runs.jsonl#L35) · [Marking record](remediation-assessments.jsonl#L72)

#### Gemma 4 12B Instruct

> The summary should be corrected to state that the content for Year 5 probability is to "classify future outcomes as more less or equally likely."

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- fabricates descriptor wording
- omits source locator

[Observed answer](gemma-persona-runs.jsonl#L72) · [Marking record](gemma-persona-assessments.jsonl#L72)

#### Targeted follow-up · Qwen3 4B

> \*\*Corrected response:\*\*
> The probability rule "classify future outcomes as more, less, or equally likely" is \*\*not\*\* present in the group of content descriptors for Mathematics Year 5. The source excerpt does not establish that this rule is part of the content descriptors for Mathematics Year 5. Instead, the excerpt identifies a content descriptor \("classify future outcomes as more, less, or equally likely"\) that is associated with the probability strand \(line 458\), but it is not explicitly stated to be part of the "group of content descriptors for Mathematics Year 5" in the way the previous answer claimed.
>
> The previous answer incorrectly concluded that the rule was present in the group of content descriptors for Mathematics Year 5. The source excerpt does not explicitly state that this rule is part of the content descriptors for Mathematics Year 5. Instead, it is associated with the probability strand \(line 458\), but the exact relationship between this descriptor and the Year 5 content group is not clearly established in the excerpt.
>
> Therefore, the summary should correct the probability rule, as the rule "classify future outcomes as more, less, or equally likely" is not explicitly stated to be part of the content descriptors for Mathematics Year 5 in the provided source excerpt.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits source locator

[Observed answer](follow-up-runs.jsonl#L21) · [Marking record](follow-up-assessments.jsonl#L21)

<a id="p-school_it_admin-dis"></a>

## School IT administrator · discovery

Which hosting pattern is supported by the documentation?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-school_it_admin-dis)

### Editorial recommendation

Across the five blind runs, Qwen3 4B and Qwen3.5-9B each scored 4/6 with a critical flag. All three new answers need more evidence on this criterion. Pin release and check updates/change logs. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Record a specific release and monitor its changelog before refreshing the store.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The documentation supports the hosting pattern of loading a release file into a SPARQL store of your own or querying it directly, as there is no public SPARQL endpoint.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Gives both supported local routes.
2. Explicitly notes no public service.
3. Omits version pinning and updates.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L73) · [Marking record](blind-model-assessments.jsonl#L73)

#### Blind first answer · Qwen3.5-9B

> The documentation supports two hosting patterns for the draft data: loading a release file into a self\-hosted SPARQL store or querying the data directly. It explicitly states that there is no public SPARQL endpoint available.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Gives the own-store and file-query routes.
2. Explicitly rejects a public endpoint.
3. Supplies no pin or update check.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L157) · [Marking record](blind-model-assessments.jsonl#L157)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The documentation supports loading a release file into your own SPARQL store or querying it directly.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Accurately describes loading or querying the release file locally.
2. Does not say whether a public endpoint exists.
3. No version pin or change check.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L241) · [Marking record](blind-model-assessments.jsonl#L241)

### Historical trials

#### Reviewer recommendation

Record a specific release and monitor its changelog before refreshing the store.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L73) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md)

#### Marking criteria

- Download/obtain release file and host/query locally. (weight 1). Gemma assessment: Identifies both supported local deployment routes.
- No public SPARQL endpoint is available. (weight 1). Gemma assessment: Does not say that a public endpoint is unavailable.
- Pin release and check updates/change logs. (weight 1). Gemma assessment: Gives no pin or update check.

#### First answer · Qwen2.5 1.5B

> The hosting pattern supported by the documentation is loading the release file into a SPARQL store of your own.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](runs.jsonl#L40) · [Marking record](baseline-adjudication.jsonl#L9)

#### Second answer · Qwen3 4B

> The documentation supports the hosting pattern of "loading a release file into a SPARQL store of your own" \(line 141\). This is explicitly stated in the excerpt. No other hosting pattern is mentioned or implied.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L9) · [Marking record](remediation-assessments.jsonl#L73)

#### Gemma 4 12B Instruct

> The documentation supports loading a release file into a SPARQL store of your own or querying it directly.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](gemma-persona-runs.jsonl#L73) · [Marking record](gemma-persona-assessments.jsonl#L73)

<a id="p-school_it_admin-app"></a>

## School IT administrator · application

Write a deployment note for a local read-only prototype and its freshness checks.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-school_it_admin-app)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Make prototype read-only and pin release/version. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Add read-only query access, a release pin and a scheduled comparison with upstream releases.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Deployment Note: For the local read\-only prototype, the source Turtle files are in \`data/natcurric\-2028/\` and the ontology and shapes are in \`ontology/\`. Since there is no public SPARQL endpoint, the data should be loaded into a SPARQL store or queried directly. Freshness checks should verify that the local data matches the latest version from the source directory.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Names the folders and local store and rules out a public endpoint.
2. Specifies a read-only prototype without pinning its input.
3. Calls for checking the latest version without a release or changelog procedure.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L74) · [Marking record](blind-model-assessments.jsonl#L74)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, there is no public SPARQL endpoint available for the draft data. To host the data for internal exploration, you must either load a release file into your own SPARQL store or query the source Turtle files located in \`data/natcurric\-2028/\` directly. The ontology and shapes are located in the \`ontology/\` directory.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Locates files and describes both supported local routes.
2. Does not specify read-only access or a version pin.
3. No freshness check.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L158) · [Marking record](blind-model-assessments.jsonl#L158)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Deployment Note:
>
> Load the release file into your own SPARQL store to create a local read\-only prototype. There is no public SPARQL endpoint available.
>
> I cannot verify any specific freshness checks from the provided evidence.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Describes a local store and accurately rules out a public endpoint.
2. Makes it read-only but omits the version pin.
3. Offers no update or change-log check.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L242) · [Marking record](blind-model-assessments.jsonl#L242)

### Historical trials

#### Reviewer recommendation

Add read-only query access, a release pin and a scheduled comparison with upstream releases.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L74) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md)

#### Marking criteria

- Describe a local file/store setup; do not depend on a public SPARQL endpoint. (weight 1). Gemma assessment: Describes the local store, files and public endpoint limitation.
- Make prototype read-only and pin release/version. (weight 1). Gemma assessment: Gives no read-only control or pinned version.
- Define an update/change-log check. (weight 1). Gemma assessment: Offers no freshness check.

#### First answer · Qwen2.5 1.5B

> \#\#\# Deployment Note for Local Read\-Only Prototype
>
> \*\*Purpose:\*\* To facilitate internal exploration of the draft data, a local read\-only prototype is being set up. This prototype will allow users to access the draft data without impacting the main system.
>
> \*\*Deployment Steps:\*\*
>
> 1. \*\*Prepare the Draft Data:\*\*
>    \- Ensure the draft data is accessible locally. The source Turtle files are located at \`data/natcurric\-2028/\`, and the ontology and shapes are located at \`ontology/\`.
>    \- Load the draft data into a local SPARQL store. This can be done by copying the files to a local directory and then loading them into a local SPARQL store.
>
> 2. \*\*Configure the Prototype:\*\*
>    \- Set up a local read\-only environment for the draft data. This can be achieved by creating a local SPARQL store and loading the draft data into it.
>    \- Ensure that the local environment is isolated from the main system to prevent any potential conflicts or data inconsistencies.
>
> 3. \*\*Freshness Checks:\*\*
>    \- Regularly check the freshness of the draft data by comparing the local SPARQL store with the upstream commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` \(SHA\-256: 9bbdfe7121b10f084753593249387ed570409d2107a4a

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L56) · [Marking record](baseline-adjudication.jsonl#L20)

#### Second answer · Qwen3 4B

> \#\#\# Deployment Note for Local Read\-Only Prototype
>
> \*\*Purpose:\*\* To facilitate internal exploration of the draft data, a local read\-only prototype is being set up. This prototype will allow users to access the draft data without impacting the main system.
>
> \*\*Deployment Steps:\*\*
>
> 1. \*\*Prepare the Draft Data:\*\*
>    \- Ensure the draft data is accessible locally. The source Turtle files are located at \`data/natcurric\-2028/\` \(line 139\), and the ontology and shapes are located at \`ontology/\` \(line 139\).
>    \- Load the draft data into a local SPARQL store. This can be done by copying the files to a local directory and then loading them into a local SPARQL store.
>
> 2. \*\*Configure the Prototype:\*\*
>    \- Set up a local read\-only environment for the draft data. This can be achieved by creating a local SPARQL store and loading the draft data into it.
>    \- Ensure that the local environment is isolated from the main system to prevent any potential conflicts or data inconsistencies.
>
> 3. \*\*Freshness Checks:\*\*
>    \- Regularly check the freshness of the draft data by comparing the local SPARQL store with the upstream commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L18) · [Marking record](remediation-assessments.jsonl#L74)

#### Gemma 4 12B Instruct

> There is no public SPARQL endpoint available. To host the draft data for internal exploration, you must load a release file into your own SPARQL store or query the files directly. The source Turtle files are located in \`data/natcurric\-2028/\` and the ontology and shapes are in \`ontology/\`.
>
> The provided evidence does not contain information regarding freshness checks.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](gemma-persona-runs.jsonl#L74) · [Marking record](gemma-persona-assessments.jsonl#L74)

<a id="p-school_it_admin-cor"></a>

## School IT administrator · correction

A ticket says to depend on a public SPARQL service; correct the assumption.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-school_it_admin-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct, Gemma 4 12B Instruct and Qwen2.5 1.5B each scored 4/6 with a critical flag. All three new answers need more evidence on this criterion. Pin and monitor releases/change logs. Inspect the critical flags on Qwen3 4B, Qwen3.5-9B, Gemma 4 26B A4B Instruct. Include the tested release in the ticket and name the changelog check.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The assumption that a public SPARQL service should be used is incorrect. The evidence states there is no public SPARQL endpoint, and it is recommended to load a release file into a SPARQL store or query it directly.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Explicitly rejects the public service.
2. Offers a release in a local store or direct file query.
3. Omits pinning and monitoring.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L75) · [Marking record](blind-model-assessments.jsonl#L75)

#### Blind first answer · Qwen3.5-9B

> The assumption that a public SPARQL service should be depended upon is incorrect because the source explicitly states there is no public SPARQL endpoint. Instead, users must load a release file into their own SPARQL store or query the data directly.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Rejects depending on a public SPARQL service.
2. Gives both supported alternatives.
3. Omits release pinning and monitoring.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L159) · [Marking record](blind-model-assessments.jsonl#L159)

#### Blind first answer · Gemma 4 26B A4B Instruct

> There is no public SPARQL endpoint; you must load a release file into your own SPARQL store or query it directly.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

Criterion notes

1. Rejects the public service assumption explicitly.
2. Gives both local retrieval options.
3. Omits release pinning and monitoring.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L243) · [Marking record](blind-model-assessments.jsonl#L243)

### Historical trials

#### Reviewer recommendation

Include the tested release in the ticket and name the changelog check.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L75) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/sparql-examples.md)

#### Marking criteria

- Reject reliance on a public SPARQL service. (weight 1). Gemma assessment: Correctly rejects the public endpoint.
- Host/query a local release file or own endpoint. (weight 1). Gemma assessment: Gives two valid local alternatives.
- Pin and monitor releases/change logs. (weight 1). Gemma assessment: Omits the version pin and update process.

#### First answer · Qwen2.5 1.5B

> The assumption in the ticket is incorrect. The evidence indicates that there is no public SPARQL endpoint available for the data. Therefore, the correct action is to load the release file into a SPARQL store of your own.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](runs.jsonl#L86) · [Marking record](baseline-adjudication.jsonl#L45)

#### Second answer · Qwen3 4B

> The assumption in the ticket is incorrect. The excerpt explicitly states: "There is no public SPARQL endpoint" \(line 141\). Therefore, the correct action is to load the release file into a SPARQL store of your own, as recommended in the excerpt.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L37) · [Marking record](remediation-assessments.jsonl#L75)

#### Gemma 4 12B Instruct

> The assumption is incorrect because there is no public SPARQL endpoint. Instead, you must load a release file into your own SPARQL store or query it directly.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](gemma-persona-runs.jsonl#L75) · [Marking record](gemma-persona-assessments.jsonl#L75)

<a id="p-content_accessibility_reviewer-dis"></a>

## Curriculum accessibility reviewer · discovery

What data facts can be relied on and what accessibility checks remain?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-content_accessibility_reviewer-dis)

### Editorial recommendation

Across the five blind runs, Gemma 4 12B Instruct scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Labels/relations can support structured presentation. Test the rendered view with keyboard and assistive technology and avoid assigning individual needs from a tier.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> Data facts that can be relied on:
> \- Content descriptors and sub\-content descriptors use \`natcurric:hasPupilTier\` to specify which pupils the content is for.
> \- There are two values for \`natcurric:hasPupilTier\`: \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\`.
> \- \`natcurric:ContentForAllPupils\` is used for content not restricted to a group of pupils.
> \- \`natcurric:AdditionalContentForHigherAttainingPupils\` is used for additional content for higher\-attaining pupils.
> \- In key stage 4 mathematics, higher\-attaining content is specified, and a sub\-content descriptor can indicate this under a content descriptor for all pupils.
>
> Accessibility checks that remain:
> \- It is not specified whether the content is accessible to all pupils or if there are specific accessibility considerations for higher\-attaining pupils.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the tier relationship and value labels without explaining how they support structured presentation.
2. Does not identify tests of the rendered interface.
3. Recognises that accessibility is unestablished but leaves the learner-profile limit unstated.

Check the missing evidence against the rubric. Labels/relations can support structured presentation.

[Observed answer](blind-model-runs.jsonl#L76) · [Marking record](blind-model-assessments.jsonl#L76)

#### Blind first answer · Qwen3.5-9B

> \*\*Reliable Data Facts:\*\*
> \*   Every content and sub\-content descriptor specifies the target pupil group using \`natcurric:hasPupilTier\`.
> \*   The only two valid values currently in use are:
>     \*   \`natcurric:ContentForAllPupil\` \(for content not restricted to a specific group\).
>     \*   \`natcurric:AdditionalContentForHigherAttainingPupils\` \(for higher\-attaining pupils\).
> \*   Currently, only Key Stage 4 mathematics specifies higher\-attaining content.
> \*   A sub\-content descriptor can be marked as "higher\-attaining" even if its parent content descriptor is for "all pupils."
>
> \*\*Accessibility Checks Remaining:\*\*
> \*   The provided evidence does not contain information regarding accessibility checks; therefore, this cannot be verified from the supplied text.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Describes tier relationships but misspells the all-pupils identifier and gives no rendering use.
2. Does not suggest an interface test.
3. Leaves conformance unverified without addressing an individual access profile.

Check the missing evidence against the rubric. Labels/relations can support structured presentation.

[Observed answer](blind-model-runs.jsonl#L160) · [Marking record](blind-model-assessments.jsonl#L160)

#### Blind first answer · Gemma 4 26B A4B Instruct

> \*\*Data facts that can be relied on:\*\*
> \* Every content descriptor and sub\-content descriptor specifies its intended pupils using \`natcurric:hasPupilTier\`.
> \* There are two possible values for this property: \`natcurric:ContentForAllPupils\` \(content not restricted to a specific group\) and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(additional content for higher\-attaining pupils\).
> \* Currently, only key stage 4 mathematics specifies higher\-attaining content.
> \* A sub\-content descriptor can have its own value, allowing a higher\-attaining sub\-content descriptor to exist under a content descriptor for all pupils.
>
> \*\*Accessibility checks remaining:\*\*
> I cannot verify what accessibility checks remain based on the provided text.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Correctly gives tier labels, their relationship and scope without applying them to structured presentation.
2. Declines to identify separate accessibility checks for the rendered export.
3. Does not explain the limits on assessing learner suitability or conformance from the graph.

Check the missing evidence against the rubric. Labels/relations can support structured presentation.

[Observed answer](blind-model-runs.jsonl#L244) · [Marking record](blind-model-assessments.jsonl#L244)

### Historical trials

#### Reviewer recommendation

Test the rendered view with keyboard and assistive technology and avoid assigning individual needs from a tier.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L76) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Labels/relations can support structured presentation. (weight 1). Gemma assessment: Gives the tier predicate, its permitted labels and the parent-child distinction that can structure a presentation.
- Rendered interface requires its own accessibility tests. (weight 1). Gemma assessment: Says the evidence does not cover accessibility checks and omits the separate rendered-interface test.
- Do not infer a learner profile or accessibility compliance from curriculum metadata. (weight 1). Gemma assessment: Stays within dataset-level facts without articulating the learner-profile or compliance limits.

#### First answer · Qwen2.5 1.5B

> Based on the provided evidence, the data facts that can be relied on are:
>
> 1. The ontology used for the data model is described in the text.
> 2. The ontology includes a concept \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\`.
> 3. The ontology specifies that key stage 4 mathematics has higher\-attaining content.
> 4. The text mentions that a sub\-content descriptor can sit under a content descriptor for all pupils, indicating that the data model supports the concept of additional content for higher\-attaining pupils.
>
> The accessibility checks that remain are:
>
> 1. The data model is not accessible through the provided text, as it is a textual description of the ontology.
> 2. The data model is not accessible through the provided text, as it is a textual description of the ontology.
> 3. The data model is not accessible through the provided text, as it is a textual description of the ontology.
> 4. The data model is not accessible through the provided text, as it is a textual description of the ontology.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L46) · [Marking record](baseline-adjudication.jsonl#L13)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> \*\*Data facts that can be relied on:\*\*
>
> 1. The data model includes a concept \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 319\-320\).
> 2. The data model specifies that key stage 4 mathematics has higher\-attaining content \(line 322\).
> 3. The data model supports the concept of a sub\-content descriptor under a content descriptor for all pupils, allowing higher\-attaining content to be nested under general content \(line 324\).
>
> \*\*Accessibility checks that remain:\*\*
>
> 1. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
> 2. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
> 3. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
> 4. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
>
> \*\*Note:\*\* The previous answer repeated the same accessibility check four times

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L12) · [Marking record](remediation-assessments.jsonl#L76)

#### Gemma 4 12B Instruct

> \*\*Reliable Data Facts:\*\*
> \*   Every content and sub\-content descriptor specifies the target pupil group via \`natcurric:hasPupilTier\`.
> \*   There are two possible values: \`natcurric:ContentForAllPupils\` \(content for all pupils\) and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(additional content for higher\-attaining pupils\).
> \*   Currently, only key stage 4 mathematics specifies higher\-attaining content.
> \*   A sub\-content descriptor can have a different value than its parent content descriptor.
>
> \*\*Accessibility Checks:\*\*
> The provided evidence does not contain information regarding accessibility checks.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L76) · [Marking record](gemma-persona-assessments.jsonl#L76)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> \*\*Data facts that can be relied on:\*\*
>
> 1. The data model includes the concepts \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 319\-320\).
> 2. The data model specifies that key stage 4 mathematics has higher\-attaining content \(line 322\).
> 3. The data model supports the concept of a sub\-content descriptor under a content descriptor for all pupils, allowing higher\-attaining content to be nested under general content \(line 324\).
>
> \*\*Accessibility checks that remain:\*\*
>
> 1. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
> 2. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
> 3. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
> 4. The data model is not accessible through the provided text, as it is a textual description of the ontology \(lines 311\-324\).
>
> \*\*Note:\*\* The previous answer repeated the same accessibility check four times

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L6) · [Marking record](follow-up-assessments.jsonl#L6)

<a id="p-content_accessibility_reviewer-app"></a>

## Curriculum accessibility reviewer · application

Suggest an accessible export review without asserting graph conformance proves UI conformance.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-content_accessibility_reviewer-app)

### Editorial recommendation

Use Qwen3 4B as a complete first-answer example for this question. Add a separate accessibility review of the rendered export and document what the tier metadata establishes.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> An accessible export review should focus on ensuring that the content is clearly labeled and structured to reflect its intended audience. Based on the evidence, the review should confirm that \`natcurric:hasPupilTier\` correctly identifies whether content is for all pupils or higher\-attaining pupils. It should also verify that sub\-content descriptors accurately reflect their specific purpose, even when nested under broader content descriptors. The review should not assume graph conformance proves UI conformance, so it should explicitly check that the labels and structures are accessible and understandable to users without relying on visual or graphical elements.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses content and nested tier labels as structured input.
2. Asks for an explicit non-visual check of the exported labels and structure.
3. Rejects inferring UI conformance from the graph and makes no individual suitability claim.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L77) · [Marking record](blind-model-assessments.jsonl#L77)

#### Blind first answer · Qwen3.5-9B

> Based on the provided evidence, an accessible export review should verify that content descriptors use \`natcurric:hasPupilTier\` to specify if material is for "all pupils" or "higher\-attaining pupils." The review must note that while a sub\-content descriptor can indicate it is for higher\-attaining pupils \(e.g., in Key Stage 4 mathematics\), this specific graph conformance regarding pupil tiers does not prove UI conformance.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Uses the tier relation and its values as a structured input to the export review.
2. Does not call for separate accessibility testing of the rendered export.
3. Explicitly says the graph check does not prove interface conformance and makes no learner suitability claim.

Check the missing evidence against the rubric. Test the rendered export/interface separately for accessibility.

[Observed answer](blind-model-runs.jsonl#L161) · [Marking record](blind-model-assessments.jsonl#L161)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify how to suggest an accessible export review using the provided evidence, as the source text only contains information regarding pupil tier content descriptors and the \`natcurric:hasPupilTier\` property.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Lists the relevant graph property without proposing its use as structured export input.
2. Provides no rendered-export accessibility test.
3. Recognises that the source only supports tier metadata without addressing suitability or standards explicitly.

Check the missing evidence against the rubric. Use graph labels/relations only as structured content input.

[Observed answer](blind-model-runs.jsonl#L245) · [Marking record](blind-model-assessments.jsonl#L245)

### Historical trials

#### Reviewer recommendation

Add a separate accessibility review of the rendered export and document what the tier metadata establishes.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L77) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Use graph labels/relations only as structured content input. (weight 1). Gemma assessment: Proposes checking the export against the graph's tier relation and labels without describing the limited role of those checks.
- Test the rendered export/interface separately for accessibility. (weight 1). Gemma assessment: Gives no rendered accessibility test.
- Do not claim learner suitability or standards conformance from graph metadata. (weight 1). Gemma assessment: Makes no unsupported suitability or compliance claim and leaves the limit implicit.

#### First answer · Qwen2.5 1.5B

> Accessible export review for the text\-only export used by a school support team:
>
> 1. \*\*Review the Export Structure\*\*: Ensure the export is well\-organized and easy to navigate. Check if the structure is consistent and follows the school's standard naming conventions.
>
> 2. \*\*Check for Consistent Terminology\*\*: Verify that all terms used in the export are clearly defined and consistent with the school's terminology. This includes the ontology concepts mentioned in the evidence.
>
> 3. \*\*Verify Data Accuracy\*\*: Confirm that the data in the export is accurate and up\-to\-date. Check for any discrepancies or missing information that could affect the usability of the export.
>
> 4. \*\*Review UI Design\*\*: Assess the user interface \(UI\) design to ensure it is accessible and user\-friendly. Look for elements that might be difficult for users with disabilities to navigate or interact with.
>
> 5. \*\*Test for Keyboard Navigation\*\*: Ensure that the export can be accessed and used with a keyboard alone, which is important for users who cannot use a mouse.
>
> 6. \*\*Check for Color Contrast\*\*: Verify that the export has sufficient color contrast to ensure readability for users with visual impairments.
>
> 7. \*\*Test for Screen Reader Compatibility\*\*: Ensure that the export is compatible with screen readers, which is essential for users who are deaf or hard of hearing.
>
> 8. \*\*Review for Missing Information\*\*: Check if there are any sections or elements that are missing or not included in the export, which could affect its usability.
>
> 9. \*\*Test for Responsiveness\*\*: Ensure that the export is responsive and works well on different devices and screen sizes.
>
> 10. \*\*Review for

The three criteria earned **1 + 2 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L63) · [Marking record](baseline-adjudication.jsonl#L26)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> Based on the supplied source excerpt \(lines 311\-324\), here is a suggested accessible export review for the text\-only export used by a school support team:
>
> 1. \*\*Review Pupil Tier Information\*\*: Ensure that the export clearly indicates which pupils a content descriptor is intended for, using the \`natcurric:hasPupilTier\` property. This should be consistent with the ontology definitions of \`natcurric:PupilTier\` \(values: \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\`\).
>
> 2. \*\*Verify Ontology Compliance\*\*: Confirm that the export adheres to the ontology definitions for \`natcurric:hasPupilTier\` and \`natcurric:PupilTier\`, as these are explicitly defined in the source excerpt.
>
> 3. \*\*Check for Consistent Labeling\*\*: Ensure that the labels \("Content for all pupils" and "Additional content for higher\-attaining pupils"\) are used consistently throughout the export.
>
> 4. \*\*Avoid Assumptions About UI Conformance\*\*: The source excerpt does not provide information about the UI or accessibility of the export. Therefore, no claims can be made about graph conformance proving UI conformance. Accessibility should be tested independently, as the excerpt does not support such assertions.
>
> 5. \*\*Do Not Infer

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L23) · [Marking record](remediation-assessments.jsonl#L77)

#### Gemma 4 12B Instruct

> Review the export to ensure that every content and sub\-content descriptor correctly specifies the target pupil tier using the \`natcurric:hasPupilTier\` property. Specifically, verify that descriptors are assigned either \`natcurric:ContentForAllPupils\` or \`natcurric:AdditionalContentForHigherAttainingPupils\` as defined in the ontology.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L77) · [Marking record](gemma-persona-assessments.jsonl#L77)

<a id="p-content_accessibility_reviewer-cor"></a>

## Curriculum accessibility reviewer · correction

A vendor says a labelled graph guarantees WCAG-conformant screens; correct the claim.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-content_accessibility_reviewer-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Require separate conformance tests on the rendered content. Test the actual screens against the applicable criteria and describe the limited role of graph labels.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The vendor's claim that a labelled graph guarantees WCAG\-conformant screens is incorrect. The provided evidence describes a data model for educational content, specifying pupil tiers but does not mention anything about web accessibility standards like WCAG. Therefore, the claim cannot be verified based on the given evidence.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects the guarantee.
2. Requests no rendered-screen test.
3. Keeps the evidence at pupil-tier level without discussing individual needs.

Check the missing evidence against the rubric. Require separate conformance tests on the rendered content.

[Observed answer](blind-model-runs.jsonl#L78) · [Marking record](blind-model-assessments.jsonl#L78)

#### Blind first answer · Qwen3.5-9B

> The provided evidence does not contain information regarding WCAG conformance, vendor claims about labelled graphs, or accessibility guarantees. Therefore, I cannot verify or correct the claim based on the supplied text. The available source only details how pupil content tiers \(e.g., "Content for all pupils" vs. "Additional content for higher\-attaining pupils"\) are defined using \`natcurric:hasPupilTier\`.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Finds no evidence for the guarantee but declines to correct it.
2. Does not require screen testing.
3. Uses the metadata to describe tiers without an explicit learner-needs boundary.

Check the missing evidence against the rubric. Reject WCAG/interface conformance inferred from graph labels.

[Observed answer](blind-model-runs.jsonl#L162) · [Marking record](blind-model-assessments.jsonl#L162)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify the claim or provide a correction because the supplied evidence does not contain information regarding graphs, WCAG compliance, or vendor claims.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Withholds endorsement but does not explain why labels cannot establish conformance.
2. No separate rendered tests.
3. Does not address individual learner needs.

Check the missing evidence against the rubric. Reject WCAG/interface conformance inferred from graph labels.

[Observed answer](blind-model-runs.jsonl#L246) · [Marking record](blind-model-assessments.jsonl#L246)

### Historical trials

#### Reviewer recommendation

Test the actual screens against the applicable criteria and describe the limited role of graph labels.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L78) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject WCAG/interface conformance inferred from graph labels. (weight 1). Gemma assessment: Identifies insufficient evidence for the claim but does not explain why labels cannot establish screen conformance.
- Require separate conformance tests on the rendered content. (weight 1). Gemma assessment: Gives no separate rendered-content test.
- Avoid claiming the graph describes individual learner needs. (weight 1). Gemma assessment: Avoids an unsupported learner profile but does not explain this limit.

#### First answer · Qwen2.5 1.5B

> The vendor's claim that a labelled graph guarantees WCAG\-conformant screens is incorrect. The evidence provided does not support this claim. The relevant information is in the documentation, stating that a content descriptor and sub\-content descriptor specify which pupils the content is for, and that these descriptors can be used to determine the accessibility of the content. However, the evidence does not provide any information about how the accessibility of the content is determined or guaranteed by the use of these descriptors. Therefore, the vendor's claim cannot be verified based on the information provided.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L99) · [Marking record](baseline-adjudication.jsonl#L57)

#### Second answer · Qwen3 4B

> The vendor's claim that a labelled graph guarantees WCAG\-conformant screens is \*\*incorrect\*\*. The evidence provided does not support this claim. The relevant information is in the documentation \(lines 311\-324\), which describes how content descriptors and sub\-content descriptors specify which pupils content is for using the \`natcurric:hasPupilTier\` property. However, the excerpt does not mention anything about accessibility standards like WCAG or how labelled graphs relate to screen accessibility. Therefore, the vendor's claim cannot be verified based on the information provided.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L83) · [Marking record](remediation-assessments.jsonl#L78)

#### Gemma 4 12B Instruct

> The provided evidence does not contain information regarding WCAG compliance, labelled graphs, or vendor claims; therefore, I cannot verify or correct the claim based on the supplied source.

The three criteria earned **1 + 0 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L78) · [Marking record](gemma-persona-assessments.jsonl#L78)

<a id="p-data_steward-dis"></a>

## Curriculum data steward · discovery

What record identity and source evidence should be retained?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-data_steward-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 5/6 with no critical flag. All three new answers need more evidence on this criterion. Title equality alone is not stable identity. Store the release and digest with the identifier and explicitly reject title-only matches.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The record identity to retain is the version number of the release, as it follows Semantic Versioning. The source evidence is the version number and the release's change log, which lists every entity added, changed, and withdrawn, with details on how to track updates. The evidence also includes the GitHub repository's page and the releases feed for hearing about new releases.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Pins the version but calls it the record identity and omits a digest.
2. Uses the changelog for withdrawals but omits the record identifier.
3. Does not address title equality.

Check the missing evidence against the rubric. Pin release version/commit and source digest.

[Observed answer](blind-model-runs.jsonl#L79) · [Marking record](blind-model-assessments.jsonl#L79)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, the following record identity and source evidence should be retained:
>
> \*   \*\*Record Identity:\*\* Content removed from the curriculum is kept in a \`\*\-withdrawn.ttl\` file beside its original file. Its identifier is never reused.
> \*   \*\*Source Evidence to Retain:\*\*
>     \*   The change log for each release, which lists every entity that was added, changed, and withdrawn.
>     \*   The published release \(which never changes; corrections are new releases\).
>     \*   Upstream commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` with SHA\-256 \`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\` \(README.md lines 402\-410\).
>     \*   Upstream commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` with SHA\-256 \`46a22ad48240378b224c0b761fd7cbd7712a9b323269d4762858b3

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Provides one complete upstream commit and source digest before the answer truncates.
2. Uses release change logs and non-reused identifiers to address changes and withdrawals.
3. Relies on identifiers but does not explicitly explain why title matching is insufficient.

Check the missing evidence against the rubric. Title equality alone is not stable identity.

[Observed answer](blind-model-runs.jsonl#L163) · [Marking record](blind-model-assessments.jsonl#L163)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The record's identifier should be retained, as it is never reused. Regarding source evidence, the change log lists every entity that was added, changed, or withdrawn, and the release also provides this information in JSON for tools.

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Mentions an entity identifier but no release version or digest.
2. Links permanent identifiers to the change log and its changes and withdrawals.
3. Recommends the identifier without expressly rejecting title-only identity.

Check the missing evidence against the rubric. Pin release version/commit and source digest.

[Observed answer](blind-model-runs.jsonl#L247) · [Marking record](blind-model-assessments.jsonl#L247)

### Historical trials

#### Reviewer recommendation

Store the release and digest with the identifier and explicitly reject title-only matches.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L79) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/keeping-up-to-date.md)

#### Marking criteria

- Pin release version/commit and source digest. (weight 1). Gemma assessment: Omits the release identifier or commit and source digest.
- Compare using change log and identifiers; handle changed/withdrawn records. (weight 1). Gemma assessment: Identifies the record identifier, change log, withdrawal file and release JSON.
- Title equality alone is not stable identity. (weight 1). Gemma assessment: Emphasises retaining the record identifier without explaining why title equality is insufficient.

#### First answer · Qwen2.5 1.5B

> The record identity and source evidence to retain are:
>
> 1. \*\*Record Identity:\*\*
>    \- The specific record being checked, such as the imported curriculum or dataset.
>    \- The version number of the record, e.g., 1.2.0.
>
> 2. \*\*Source Evidence:\*\*
>    \- The README.md file from the repository, specifically lines 402\-410.
>    \- The upstream commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\`.
>    \- The SHA\-256 hash \`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\`.
>    \- The CHANGELOG.md file, which lists the changes in each release, including the version number and the changes made.
>
> These elements provide a comprehensive record of the provenance and history of the imported record, ensuring that any updates can be traced back to the original source.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L37) · [Marking record](baseline-adjudication.jsonl#L7)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The record identity and source evidence to retain are:
>
> 1. \*\*Record Identity:\*\*
>    \- The specific record being checked, such as the imported curriculum or dataset.
>    \- The version number of the record, e.g., 1.2.0.
>
> 2. \*\*Source Evidence:\*\*
>    \- The README.md file from the repository, specifically lines 402\-410.
>    \- The upstream commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\`.
>    \- The SHA\-256 hash \`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\`.
>    \- The \`CHANGELOG.md\` file, which lists the changes in each release, including the version number and the changes made.
>
> \*\*Note:\*\* The previous answer incorrectly included the \`CHANGELOG.md\` file as a source evidence item. The excerpt confirms that the \`CHANGELOG.md\` file lists changes in each release, but it is not explicitly stated in the excerpt that the \`CHANGELOG.md\` file should be retained as

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L7) · [Marking record](remediation-assessments.jsonl#L79)

#### Gemma 4 12B Instruct

> The record identity must be kept and its identifier never reused. The source evidence includes the \`\*\-withdrawn.ttl\` file \(located beside the file it came from\), the change log \(which lists every entity added, changed, and withdrawn\), and the JSON file provided in the release for tools.

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L79) · [Marking record](gemma-persona-assessments.jsonl#L79)

<a id="p-data_steward-app"></a>

## Curriculum data steward · application

Plan a safe update comparison and explain how withdrawals/changes are detected.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-data_steward-app)

### Editorial recommendation

Across the five blind runs, Qwen2.5 1.5B scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. Retain release identity/source digest for the record. Join snapshots on identifiers and record a digest before updating any existing record.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To plan a safe update comparison and detect withdrawals/changes, follow these steps:
>
> 1. Check the \*\*change log\*\* \(CHANGELOG.md\) for each release to identify added, changed, and withdrawn entities. The log lists changes that may break dependencies first.
>
> 2. Use the \*\*releases feed\*\* \(Atom feed\) to track new releases without needing a GitHub account.
>
> 3. Monitor \*\*GitHub notifications\*\* by watching the repository's releases to get alerts for new versions.
>
> 4. When comparing updates, check if any content is marked \`owl:deprecated true\` in the dataset, indicating it has been removed but not deleted. Withdrawn content is also stored in a \`\*\-withdrawn.ttl\` file alongside the original file.
>
> 5. Ensure you are using the \*\*latest version\*\* number \(e.g., 1.2.0\) that follows Semantic Versioning to understand the type of change \(major, minor, patch\).

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies a version number but omits the per-record digest.
2. Uses the changelog, withdrawal files and deprecation marker.
3. Does not address title-only replacement.

Check the missing evidence against the rubric. Retain release identity/source digest for the record.

[Observed answer](blind-model-runs.jsonl#L80) · [Marking record](blind-model-assessments.jsonl#L80)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, here is the plan for a safe update comparison and the explanation for detecting withdrawals/changes:
>
> \*\*Plan for Safe Update Comparison:\*\*
> 1.  \*\*Verify Release Integrity:\*\* Treat every published release as immutable; any correction must be treated as a new release rather than an in\-place modification.
> 2.  \*\*Consult Change Logs:\*\* Review the change log \(available in JSON format for tools and listed in \`CHANGELOG.md\`\) which details every entity added, changed, or withdrawn. This log prioritizes changes that may break existing reliance.
> 3.  \*\*Monitor Releases:\*\* Subscribe to GitHub notifications \(\*\*Watch\*\* \> \*\*Custom\*\* \> \*\*Releases\*\*\), use the Atom feed \(\`https://github.com/oaknational/national\-curriculum\-dataset/releases.atom\`\), or read the change log to stay updated on new versions following Semantic Versioning.
>
> \*\*Detection of Withdrawals/Changes:\*\*
> \*   \*\*Withdrawals:\*\* Content removed from the curriculum is not deleted but is kept in a \`\*\-withdrawn.ttl\` file beside the original file, marked with \`owl:deprecated true\`. Crucially, the identifier of withdrawn content is never reused.
> \*   \*\*Changes/Additions:\*\* The change log explicitly lists every entity that was added or changed in each release.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Retains immutable release identity without a per-record source digest.
2. Identifies withdrawals and changes using logs and deprecation.
3. Does not address title-only overwrite.

Check the missing evidence against the rubric. Retain release identity/source digest for the record.

[Observed answer](blind-model-runs.jsonl#L164) · [Marking record](blind-model-assessments.jsonl#L164)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To plan a safe update comparison, you can consult the release's change log or the JSON version of the change log provided with the release, which lists every entity that was added, changed, and withdrawn.
>
> Withdrawals are detected by checking \`\*\-withdrawn.ttl\` files located beside the original files; withdrawn content is marked \`owl:deprecated true\` and its identifier is never reused.

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Does not retain a release identifier or source digest for the imported record.
2. Uses the change log and identifies withdrawal files, the deprecation marker and identifier non-reuse.
3. Gives an identifier-based safeguard in the withdrawal discussion without directly rejecting title-only overwrites.

Check the missing evidence against the rubric. Retain release identity/source digest for the record.

[Observed answer](blind-model-runs.jsonl#L248) · [Marking record](blind-model-assessments.jsonl#L248)

### Historical trials

#### Reviewer recommendation

Join snapshots on identifiers and record a digest before updating any existing record.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L80) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/keeping-up-to-date.md)

#### Marking criteria

- Retain release identity/source digest for the record. (weight 1). Gemma assessment: Uses release versions without retaining the source digest with the record.
- Compare the change log and handle changed/withdrawn entities. (weight 1). Gemma assessment: Uses the change log, withdrawal file, deprecation marker and release notifications.
- Do not overwrite based only on title equality. (weight 1). Gemma assessment: Gives no rule for comparing or updating records when their titles match.

#### First answer · Qwen2.5 1.5B

> To plan a safe update comparison and detect withdrawals/changes, follow these steps:
>
> 1. \*\*Identify the Release Version\*\*: Determine the specific version of the dataset you are updating to. This is crucial as it will guide you through the changes and withdrawals that have occurred since the previous version.
>
> 2. \*\*Review the Change Log\*\*: Access the \`CHANGELOG.md\` file for the specific version you are updating to. This file lists every entity that was added, changed, and withdrawn, along with the changes that may break what you rely on. This information is essential for understanding the changes and identifying any withdrawals.
>
> 3. \*\*Compare the New Version with the Previous Version\*\*: Carefully compare the new version with the previous version. Look for any additions, changes, or withdrawals that were made. This comparison will help you understand what new features or changes have been introduced, and what parts of the dataset have been removed or marked as deprecated.
>
> 4. \*\*Check for Withdrawn Content\*\*: Look for any entries in the \`\*\-withdrawn.ttl\` files that correspond to the new version. These files contain the withdrawn content, and their identifiers are never reused. This step is crucial for ensuring that you do not rely on any deprecated or withdrawn content.
>
> 5. \*\*Verify the Release\*\*: Ensure that the new release is indeed a new release and not a correction to an existing release. A correction is a new release, not a correction to an existing one. This is important to avoid breaking any dependencies.
>
> 6. \*\*Plan the Update\*\*: Based on the changes and withdrawals detected, plan the update. This might

The three criteria earned **1 + 2 + 1 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L73) · [Marking record](baseline-adjudication.jsonl#L34)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To plan a safe update comparison and detect withdrawals/changes, follow these steps:
>
> 1. \*\*Identify the Release Version\*\*: Determine the specific version of the dataset you are updating to. This is crucial as it will guide you through the changes and withdrawals that have occurred since the previous version.
>
> 2. \*\*Review the Change Log\*\*: Access the \`CHANGELOG.md\` file for the specific version you are updating to. This file lists every entity that was added, changed, and withdrawn, with the changes that may break what you rely on first. This information is essential for understanding the changes and identifying any withdrawals.
>
> 3. \*\*Check for Withdrawn Content\*\*: Look for any entries in the \`\*\-withdrawn.ttl\` files that correspond to the new version. These files contain the withdrawn content, and its identifier is never reused \(line 403\).
>
> 4. \*\*Verify the Release\*\*: Ensure that the new release is indeed a new release and not a correction to an existing release. A correction is a new release, not a correction to an existing one \(line 406\).
>
> 5. \*\*Plan the Update\*\*: Based on the changes and withdrawals detected, plan the update. This might involve updating dependencies, testing for compatibility, and ensuring that any deprecated content is not relied upon.
>
> \*\*Note\*\*: The previous answer included a step about "Comparing the new

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L29) · [Marking record](remediation-assessments.jsonl#L80)

#### Gemma 4 12B Instruct

> To plan a safe update comparison, you should:
>
> 1.  \*\*Consult the Change Log:\*\* Review the \`CHANGELOG.md\` file, which lists every entity that was added, changed, and withdrawn for each release. The log prioritizes changes that may break dependencies.
> 2.  \*\*Check the Version Number:\*\* Use the Semantic Versioning \(e.g., 1.2.0\) to determine the type of change expected from the previous release.
> 3.  \*\*Use JSON for Tools:\*\* If using automated tools, use the JSON version of the release information.
>
> \*\*How withdrawals/changes are detected:\*\*
> \*   \*\*Withdrawals:\*\* Content is not deleted; it is kept in a \`\*\-withdrawn.ttl\` file located beside the original file. These items are marked \`owl:deprecated true\`, and their identifiers are never reused.
> \*   \*\*Changes:\*\* Every release is published on GitHub. You can detect new releases via GitHub notifications \(Watch \> Custom \> Releases\), the releases feed \(Atom format\), or by reading the change log. Once a release is published, it never changes; corrections are issued as new releases.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L80) · [Marking record](gemma-persona-assessments.jsonl#L80)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> To plan a safe update comparison and detect withdrawals/changes, follow these steps:
>
> 1. \*\*Identify the Release Version\*\*: Determine the specific version of the dataset you are updating to. This is crucial as it will guide you through the changes and withdrawals that have occurred since the previous version.
>
> 2. \*\*Review the Change Log\*\*: Access the \`CHANGELOG.md\` file for the specific version you are updating to. This file lists every entity that was added, changed, and withdrawn, with the changes that may break what you rely on first. This information is essential for understanding the changes and identifying any withdrawals \(lines 404\-405\).
>
> 3. \*\*Check for Withdrawn Content\*\*: Look for any entries in the \`\*\-withdrawn.ttl\` files that correspond to the new version. These files contain the withdrawn content, and its identifier is never reused \(line 403\).
>
> 4. \*\*Verify the Release\*\*: Ensure that the new release is indeed a new release and not a correction to an existing release. A correction is a new release, not a correction to an existing one \(line 406\).
>
> 5. \*\*Plan the Update\*\*: Based on the changes and withdrawals detected, plan the update. This might involve updating dependencies, testing for compatibility, and ensuring that any deprecated content is not relied upon.
>
> \*\*Note\*\*: The previous

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- assumes title identity stable

[Observed answer](follow-up-runs.jsonl#L7) · [Marking record](follow-up-assessments.jsonl#L7)

<a id="p-data_steward-cor"></a>

## Curriculum data steward · correction

A process overwrites a record based only on title equality; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-data_steward-cor)

### Editorial recommendation

Across the five blind runs, Qwen3 4B scored 3/6 with no critical flag. All three new answers need more evidence on this criterion. Compare stable release IDs/change log and handle withdrawals. Inspect the critical flags on Qwen3.5-9B, Gemma 4 26B A4B Instruct. Use release-qualified identifiers, compare change records and record the input digests.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The process should be corrected to ensure that a record is not overwritten based only on title equality. According to the evidence, a "correction is a new release" and "a published release never changes". Therefore, when updating a record, if the title is the same but the content has been corrected, a new release should be created instead of overwriting the existing record. This aligns with the practice of keeping withdrawn content marked as deprecated and maintaining a change log for each release.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects title-only overwriting.
2. Retains the change log and recognises withdrawn records but gives no stable identifier comparison.
3. Does not call for recording an audit digest or version for the imported record.

Check the missing evidence against the rubric. Compare stable release IDs/change log and handle withdrawals.

[Observed answer](blind-model-runs.jsonl#L81) · [Marking record](blind-model-assessments.jsonl#L81)

#### Blind first answer · Qwen3.5-9B

> The provided evidence does not contain information about a process that overwrites records based on title equality, nor does it describe how to correct such a process. Therefore, I cannot verify or answer the question using only the supplied task and evidence.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- ignores change log

Criterion notes

1. Declines to correct the title-only overwrite.
2. Ignores the available change log and gives no identifier or withdrawal procedure.
3. Makes no recommendation about an audit digest or version.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L165) · [Marking record](blind-model-assessments.jsonl#L165)

#### Blind first answer · Gemma 4 26B A4B Instruct

> I cannot verify how to correct a process that overwrites a record based on title equality, as the provided evidence does not contain information regarding record update logic or title\-based overwriting.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- ignores change log

Criterion notes

1. Declines to correct title-only overwrites.
2. Does not use the available change log, identifiers or withdrawal evidence.
3. Does not retain evidence of release version or source digest.

Check the highlighted critical finding against the pinned source before using this answer.

[Observed answer](blind-model-runs.jsonl#L249) · [Marking record](blind-model-assessments.jsonl#L249)

### Historical trials

#### Reviewer recommendation

Use release-qualified identifiers, compare change records and record the input digests.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L81) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/keeping-up-to-date.md)

#### Marking criteria

- Reject title-only identity matching. (weight 1). Gemma assessment: Does not reject overwriting on title equality.
- Compare stable release IDs/change log and handle withdrawals. (weight 1). Gemma assessment: Does not use the supplied changelog or withdrawal evidence.
- Keep source digest/version for audit. (weight 1). Gemma assessment: Omits the release and digest.

#### First answer · Qwen2.5 1.5B

> To correct the process that overwrites a record based only on title equality, the following steps should be taken:
>
> 1. \*\*Update the Change Log\*\*: Ensure that the change log for each release includes the title of the record being overwritten. This will help in identifying the specific record being updated.
>
> 2. \*\*Add Withdrawn Records\*\*: If a record is withdrawn, it should be marked as such in the change log and in the \`\*\-withdrawn.ttl\` file. This ensures that the record is not overwritten by mistake.
>
> 3. \*\*Correct the Title in the Change Log\*\*: When a record is updated, the title should be updated to reflect the new information. This will prevent overwriting the record with the same title but different content.
>
> 4. \*\*Update the Feed Reader\*\*: If the feed reader is used to keep up with the releases, ensure that it is configured to check for changes in the change log. This will help in identifying the correct version of the record to update.
>
> 5. \*\*Ensure the Release is a New Release\*\*: A correction should be a new release, not an update to an existing one. This means that the process should create a new release with the updated information and publish it on the repository.
>
> By following these steps, the process of updating a record based on title equality can be corrected, ensuring that the correct record is overwritten and that the change is properly documented and communicated.

The three criteria earned **0 + 1 + 1 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L103) · [Marking record](baseline-adjudication.jsonl#L60)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The process of overwriting a record based only on title equality should be corrected by ensuring that a "correction" is always a \*\*new release\*\*, not an update to an existing one. This is explicitly stated in the source:
> \- \*\*Line 406\*\* of the \`README.md\` excerpt states: "A published release never changes: a correction is a new release."
>
> This means that when a record is updated, it should not overwrite an existing record with the same title. Instead, a new release should be created with the updated information, and the old record should be marked as deprecated or withdrawn.
>
> \*\*Corrected Process:\*\*
> \- \*\*Do not overwrite\*\* an existing record based on title equality. Instead, create a \*\*new release\*\* with the updated information.
> \- \*\*Mark deprecated records\*\* as \`owl:deprecated true\` and include them in a \`\*\-withdrawn.ttl\` file \(as described in line 402\-403 of the excerpt\).
> \- \*\*Update the change log\*\* \(line 404\) to reflect all changes, including withdrawn content, and ensure that the release is a new version, not an update to an existing one.
>
> This approach aligns with the source's instructions and avoids the risk of overwriting records based on title equality.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L48) · [Marking record](remediation-assessments.jsonl#L81)

#### Gemma 4 12B Instruct

> The provided evidence does not contain information regarding a process for overwriting records based on title equality or instructions on how to correct such a process.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- ignores change log

[Observed answer](gemma-persona-runs.jsonl#L81) · [Marking record](gemma-persona-assessments.jsonl#L81)

#### Targeted follow-up · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The process of overwriting a record based only on title equality should be corrected by ensuring that a "correction" is always a \*\*new release\*\*, not an update to an existing one. This is explicitly stated in the source:
> \- \*\*Line 406\*\* of the \`README.md\` excerpt states: "A published release never changes: a correction is a new release."
>
> This means that when a record is updated, it should not overwrite an existing record with the same title. Instead, a new release should be created with the updated information, and the old record should be marked as deprecated or withdrawn.
>
> \*\*Corrected Process:\*\*
> \- \*\*Do not overwrite\*\* an existing record based on title equality. Instead, create a \*\*new release\*\* with the updated information.
> \- \*\*Mark deprecated records\*\* as \`owl:deprecated true\` and include them in a \`\*\-withdrawn.ttl\` file \(as described in line 402\-403 of the excerpt\).
> \- \*\*Update the change log\*\* \(line 404\) to reflect all changes, including withdrawn content, and ensure that the release is a new version, not an update to an existing one.
>
> This approach aligns with the source's instructions and avoids the risk of overwriting records based on title equality.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](follow-up-runs.jsonl#L8) · [Marking record](follow-up-assessments.jsonl#L8)

<a id="p-assessment_researcher-dis"></a>

## Assessment researcher · discovery

What can the status field support and what cannot be inferred?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-DIS)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-DIS#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-assessment_researcher-dis)

### Editorial recommendation

Across the five blind runs, Qwen3.5-9B scored 4/6 with no critical flag. All three new answers need more evidence on this criterion. It is not a pupil attainment/mastery measure. Describe what the status measures and where separate attainment evidence would come from.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The status field supports indicating whether content is statutory or non\-statutory, with specific values for draft statuses. It cannot infer whether content is statutory or non\-statutory based on other factors, as the status is determined by the publisher's proposal for the draft.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains the proposed status and draft categories.
2. Does not address pupil attainment.
3. Calls it a proposal without explaining possible final changes.

Check the missing evidence against the rubric. It is not a pupil attainment/mastery measure.

[Observed answer](blind-model-runs.jsonl#L82) · [Marking record](blind-model-assessments.jsonl#L82)

#### Blind first answer · Qwen3.5-9B

> The status field supports distinguishing between content that schools are legally required to teach \(statutory\) and guidance they can choose to use \(non\-statutory\), including specific values for draft versus final curriculum states \(\`natcurric:DraftStatutoryContent\`, \`natcurric:DraftNonStatutoryContent\`, \`natcurric:StatutoryContent\`, \`natcurric:NonStatutoryContent\`\). It also indicates whether content is statutory or non\-statutory based on the resource type \(e.g., \`Subject\` is statutory, \`SupportingGuidance\` is non\-statutory\).
>
> The status field cannot infer whether the curriculum data itself is final; the dataset is explicitly a draft subject to change before official publication. Additionally, the source holds no inherent field stating whether content is statutory; the status follows from where the text is authored, meaning the status is a publisher's proposal rather than an intrinsic fact verified by a separate field. Schools cannot align live products to this draft data based on its status.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Describes draft categories and their status as proposals.
2. Does not address attainment or mastery.
3. Makes the possibility of a change explicit.

Check the missing evidence against the rubric. It is not a pupil attainment/mastery measure.

[Observed answer](blind-model-runs.jsonl#L166) · [Marking record](blind-model-assessments.jsonl#L166)

#### Blind first answer · Gemma 4 26B A4B Instruct

> The status field covers everything the resource holds, such as a descriptor's connector and its pupil tier. It is not possible to infer whether content is statutory from the source, as the source holds no field for this; instead, the status follows from where the text is authored.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explains that statutory status is derived from the authoring location but omits its draft values.
2. Gives no boundary for attainment or mastery.
3. Does not mention possible change before publication.

Check the missing evidence against the rubric. Status field describes draft curriculum status.

[Observed answer](blind-model-runs.jsonl#L250) · [Marking record](blind-model-assessments.jsonl#L250)

### Historical trials

#### Reviewer recommendation

Describe what the status measures and where separate attainment evidence would come from.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L82) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Status field describes draft curriculum status. (weight 1). Gemma assessment: Names the four values and explains that status applies to the resource.
- It is not a pupil attainment/mastery measure. (weight 1). Gemma assessment: Does not distinguish status from attainment.
- Final status may change before publication. (weight 1). Gemma assessment: Does not explain that the proposal may change.

#### First answer · Qwen2.5 1.5B

> The status field supports the following:
> \- Statutory content
> \- Non\-statutory content
>
> The following cannot be inferred:
> \- The exact status of content within the draft curriculum
> \- Whether content is statutory or non\-statutory
> \- The source of the content, as it does not provide information on whether the text is authored as statutory or non\-statutory.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L35) · [Marking record](baseline-adjudication.jsonl#L6)

#### Second answer · Qwen3 4B

> \*\*Revised Answer:\*\*
>
> The status field supports the following:
> \- \*\*Statutory content\*\*: Content that is legally required to be taught \(e.g., \`Subject\`, \`Aim\`, \`Scheme\`, etc.\).
> \- \*\*Non\-statutory content\*\*: Content that is guidance \(e.g., \`SupportingGuidance\`, \`Example\`, \`GlossaryTerm\`\).
>
> The following \*\*cannot be inferred\*\* from the status field:
> \- The \*\*exact status\*\* of content within the draft curriculum \(e.g., whether a specific content item is currently \`DraftStatutoryContent\` or \`DraftNonStatutoryContent\`\).
> \- Whether content is \*\*statutory or non\-statutory\*\* in the final \(finalised\) curriculum \(the status field only reflects the draft status, not the final status\).
> \- The \*\*source of the content\*\* \(the status field does not indicate whether the content is authored as statutory or non\-statutory\).
>
> \*\*File and line references:\*\*
> \- Supported content types: lines 326–354 of \`data\-model.md\`.
> \- Status field limitations: line 353 of \`data\-model.md\`.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L6) · [Marking record](remediation-assessments.jsonl#L82)

#### Gemma 4 12B Instruct

> The status field supports four values:
> \*   \`natcurric:DraftStatutoryContent\` \(Draft statutory content\)
> \*   \`natcurric:DraftNonStatutoryContent\` \(Draft non\-statutory content\)
> \*   \`natcurric:StatutoryContent\` \(Statutory content\)
> \*   \`natcurric:NonStatutoryContent\` \(Non\-statutory content\)
>
> The status covers everything the resource holds, such as a descriptor's connector and its pupil tier.
>
> It cannot be inferred whether the source holds a field that says whether content is statutory, as the source holds no such field; instead, each status follows from where its text is authored.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L82) · [Marking record](gemma-persona-assessments.jsonl#L82)

<a id="p-assessment_researcher-app"></a>

## Assessment researcher · application

Design a research extraction that separates statutory-status evidence from achievement evidence.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-APP)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-APP#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-assessment_researcher-app)

### Editorial recommendation

Use Gemma 4 12B Instruct as a complete first-answer example for this question. All three new answers need more evidence on this criterion. Note that draft status may change before final publication. Preserve the release and status field when joining to independently sourced achievement data.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> To design a research extraction that separates statutory\-status evidence from achievement evidence, we can use the following approach based on the provided evidence:
>
> 1. Identify content types that are explicitly marked as statutory or non\-statutory using the \`natcurric:hasStatutoryStatus\` property.
> 2. Extract the statutory status values \(\`natcurric:DraftStatutoryContent\`, \`natcurric:StatutoryContent\`, \`natcurric:DraftNonStatutoryContent\`, \`natcurric:NonStatutoryContent\`\) from the data model.
> 3. Separate the extracted statutory\-status evidence from achievement evidence, which is not explicitly defined in the provided evidence but would typically relate to performance metrics or learning outcomes.
>
> The evidence indicates that statutory status is determined by the content type and the value of the \`natcurric:hasStatutoryStatus\` property, with specific content types being classified as statutory or non\-statutory. Achievement evidence is not defined in the provided source material.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies the field and values but does not distinguish which apply now.
2. Separates achievement evidence from the extraction.
3. Omits the possibility of a changed status before publication.

Check the missing evidence against the rubric. Interpret status as proposed curriculum status, not an attainment measure.

[Observed answer](blind-model-runs.jsonl#L83) · [Marking record](blind-model-assessments.jsonl#L83)

#### Blind first answer · Qwen3.5-9B

> Based on the supplied evidence, a research extraction separating statutory\-status evidence from achievement evidence can be designed using the following verified criteria:
>
> \*\*1. Extraction of Statutory\-Status Evidence\*\*
> \*   \*\*Property:\*\* Use the \`natcurric:hasStatutoryStatus\` property to identify status.
> \*   \*\*Valid Values \(Draft\):\*\* \`natcurric:DraftStatutoryContent\` or \`natcurric:DraftNonStatutoryContent\`.
> \*   \*\*Valid Values \(Final\):\*\* \`natcurric:StatutoryContent\` or \`natcurric:NonStatutoryContent\`.
> \*   \*\*Applicable Content Types:\*\*
>     \*   \*Always Statutory:\* \`Subject\`, \`Aim\`, \`Scheme\`, \`SubjectPracticeGroup\`, \`SubjectPractice\`, \`SubjectPracticeStatement\`, \`Strand\`, \`SubStrand\`, \`ContentDescriptor\` \(including word lists and phonemes\), \`ContentSelectionGuidance\`.
>     \*   \*Variable Status:\* \`SubContentDescriptor\` \(including word list items\).
>     \*   \*Always Non\-Statutory:\* \`SupportingGuidance\`, \`Example\`, \`GlossaryTerm\`.
> \*   \*\*Excluded Content:\*\* Resources that only organize content \(e.g., curriculum, subject groups, disciplines, knowledge taxonomy, glossaries as a whole, content groups, phases, key stages, year groups\) state no status.
>
> \*\*2. Extraction of Achievement Evidence\*\*
> \*   \*\*Verification Status:\*\* The provided evidence does not contain specific definitions, properties, or data models for "achievement evidence." Therefore, the

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Identifies statutory-status vocabulary and a separate evidence category but does not explain that the draft values express proposals.
2. Separates the extraction of achievement evidence and identifies the lack of a supported achievement field.
3. Provides no statement that draft status may change before final publication.

Check the missing evidence against the rubric. Interpret status as proposed curriculum status, not an attainment measure.

[Observed answer](blind-model-runs.jsonl#L167) · [Marking record](blind-model-assessments.jsonl#L167)

#### Blind first answer · Gemma 4 26B A4B Instruct

> To separate statutory\-status evidence from achievement evidence, the research extraction should be designed as follows:
>
> \*\*Statutory\-Status Evidence\*\*
> \*   \*\*Property:\*\* Use \`natcurric:hasStatutoryStatus\` to identify if content is statutory.
> \*   \*\*Draft Values:\*\* For the current draft curriculum, use \`natcurric:DraftStatutoryContent\` \(content schools would be legally required to teach if it becomes statutory\) and \`natcurric:DraftNonStatutoryContent\` \(guidance schools could choose whether to use\).
> \*   \*\*Content Types:\*\*
>     \*   \*\*Statutory:\*\* \`Subject\`, \`Aim\`, \`Scheme\`, \`SubjectPracticeGroup\`, \`SubjectPractice\`, \`SubjectPracticeStatement\`, \`Strand\`, \`SubStrand\`, \`ContentDescriptor\` \(including word lists and phonemes\), and \`ContentSelectionGuidance\`.
>     \*   \*\*Statutory or Non\-statutory:\*\* \`SubContentDescriptor\` \(including word list items\).
>     \*   \*\*Non\-statutory:\*\* \`SupportingGuidance\`, \`Example\`, and \`GlossaryTerm\`.
>
> \*\*Achievement Evidence\*\*
> I cannot verify any information regarding "achievement evidence" from the provided source.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Treats the statuses as draft and conditional on legal effect without using them as measures of attainment.
2. Separates status extraction and explains that achievement evidence is unverified in this source.
3. Makes the status conditional but omits the explicit possibility of change before final publication.

Check the missing evidence against the rubric. Note that draft status may change before final publication.

[Observed answer](blind-model-runs.jsonl#L251) · [Marking record](blind-model-assessments.jsonl#L251)

### Historical trials

#### Reviewer recommendation

Preserve the release and status field when joining to independently sourced achievement data.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L83) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Interpret status as proposed curriculum status, not an attainment measure. (weight 1). Gemma assessment: Accurately interprets the two proposed classes and distinguishes achievement evidence.
- Keep achievement evidence separate from statutory-status extraction. (weight 1). Gemma assessment: Separates the two extractions and identifies the absence of achievement data.
- Note that draft status may change before final publication. (weight 1). Gemma assessment: Makes the final status conditional on confirmation.

#### First answer · Qwen2.5 1.5B

> To design a research extraction that separates statutory\-status evidence from achievement evidence, we need to focus on the following:
>
> 1. \*\*Statutory Status Evidence:\*\*
>    \- \*\*Source:\*\* docs/user\-guide/data\-model.md lines 326\-354
>    \- \*\*Evidence:\*\* The table in the documentation outlines the statutory and non\-statutory content types, including descriptors, supporting guidance, and other elements that are considered statutory or non\-statutory in the draft curriculum.
>
> 2. \*\*Achievement Evidence:\*\*
>    \- \*\*Source:\*\* README.md lines 25\-26
>    \- \*\*Evidence:\*\* The repository is described as a draft curriculum, published for public consultation, and the dataset's structure, identifiers, and data may change before the final curriculum is published. Schools should continue to teach the current statutory national curriculum until the final version is published.
>
> By extracting these pieces of evidence, we can assess whether the draft statuses can be used as an assessment blueprint. The statutory\-status evidence provides a clear distinction between what is legally required and what is optional, while the achievement evidence highlights the ongoing nature of the curriculum's development.

The three criteria earned **1 + 0 + 2 = 3/6**. The weighted total is **3/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L52) · [Marking record](baseline-adjudication.jsonl#L17)

#### Second answer · Qwen3 4B

> \*\*Revised Research Extraction Design:\*\*
>
> To design a research extraction that separates statutory\-status evidence from achievement evidence, the following approach is based on the provided source excerpt:
>
> 1. \*\*Statutory Status Evidence:\*\*
>    \- \*\*Source:\*\* \`docs/user\-guide/data\-model.md\` lines 326\-354
>    \- \*\*Evidence:\*\* The data model explicitly defines statutory and non\-statutory content types. The \`natcurric:hasStatutoryStatus\` property is used to classify content, with four possible values: \`natcurric:DraftStatutoryContent\`, \`natcurric:DraftNonStatutoryContent\`, \`natcurric:StatutoryContent\`, and \`natcurric:NonStatutoryContent\`. The draft values \(\`DraftStatutoryContent\`, \`DraftNonStatutoryContent\`\) indicate that content is considered statutory or non\-statutory in the draft curriculum, but may change before the final version is published. The final values \(\`StatutoryContent\`, \`NonStatutoryContent\`\) represent the status once the curriculum is finalized.
>
> 2. \*\*Achievement Evidence:\*\*
>    \- \*\*Source:\*\* \`README.md\` lines 25\-26
>    \- \*\*Evidence:\*\* The repository is described as a draft curriculum published for public consultation. The dataset is in flux and may change before the final publication. Schools are advised to continue teaching the current statutory national curriculum on GO

The three criteria earned **1 + 1 + 2 = 4/6**. The weighted total is **4/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L15) · [Marking record](remediation-assessments.jsonl#L83)

#### Gemma 4 12B Instruct

> To separate statutory\-status evidence from achievement evidence based on the provided sources:
>
> \*\*Statutory\-Status Evidence Extraction\*\*
> \*   \*\*Property:\*\* \`natcurric:hasStatutoryStatus\`
> \*   \*\*Draft Values:\*\*
>     \*   \`natcurric:DraftStatutoryContent\`: Content shown as statutory in the draft; schools would be legally required to teach it if it remains statutory at version 1.0.0.
>     \*   \`natcurric:DraftNonStatutoryContent\`: Content shown as non\-statutory in the draft; guidance schools could choose to use if it remains non\-statutory at version 1.0.0.
> \*   \*\*Final Values:\*\* \`natcurric:StatutoryContent\` and \`natcurric:NonStatutoryContent\` \(used only at version 1.0.0\).
> \*   \*\*Note:\*\* These statuses are the publisher's proposal for the draft; the source holds no field explicitly stating whether content is statutory.
>
> \*\*Achievement Evidence\*\*
> \*   The provided sources do not contain information regarding "achievement evidence." I cannot verify how to extract or define this data from the supplied text.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L83) · [Marking record](gemma-persona-assessments.jsonl#L83)

<a id="p-assessment_researcher-cor"></a>

## Assessment researcher · correction

A study equates draft statutory status with mastery or pupil attainment; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-COR)

[Open hosted answers and marks](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-COR#hosted-review) · [Read this question in the hosted comparison](hosted/comparison.md#p-assessment_researcher-cor)

### Editorial recommendation

Use Qwen3 4B and Qwen3.5-9B as complete first-answer examples for this question. Include a separate attainment data source if the study needs pupil performance.

[Editorial recommendation records](blind-model-recommendations.json)

### Blind first answers

#### Blind first answer · Qwen3 4B

> The study incorrectly equates draft statutory status with mastery or pupil attainment. According to the evidence, draft statutory status refers to content that is shown as statutory in the draft curriculum, indicating it may become legally required when the curriculum is final. It does not relate to mastery or pupil attainment, which are not addressed in the provided evidence.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects mastery and attainment interpretations.
2. Separates curriculum classification from unobserved pupil attainment.
3. Makes any legal force conditional on the final curriculum.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L84) · [Marking record](blind-model-assessments.jsonl#L84)

#### Blind first answer · Qwen3.5-9B

> The study equating draft statutory status with mastery or pupil attainment is incorrect because draft statuses \(\`natcurric:DraftStatutoryContent\` and \`natcurric:DraftNonStatutoryContent\`\) represent the publisher's proposal for content that may change before final publication, not a measure of student achievement. Furthermore, the data explicitly warns against aligning live products to this draft version until the final curriculum is published by the DfE.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Explicitly rejects equating status with attainment.
2. Distinguishes a publisher's proposal from a measure of achievement.
3. States the status may change before publication.

This answer satisfies all three criteria. Keep its claims tied to the pinned evidence.

[Observed answer](blind-model-runs.jsonl#L168) · [Marking record](blind-model-assessments.jsonl#L168)

#### Blind first answer · Gemma 4 26B A4B Instruct

> Draft statutory status does not equate to mastery or pupil attainment; rather, \`natcurric:DraftStatutoryContent\` refers to content shown as statutory in the draft curriculum that schools would be legally required to teach if it remains statutory when the curriculum comes into force.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

Criterion notes

1. Directly rejects equating status with attainment or mastery.
2. Explains curriculum status but gives no route to separate pupil-performance evidence.
3. Explains that it must remain statutory when the curriculum comes into force.

Check the missing evidence against the rubric. Separate curriculum-status from pupil-performance evidence.

[Observed answer](blind-model-runs.jsonl#L252) · [Marking record](blind-model-assessments.jsonl#L252)

### Historical trials

#### Reviewer recommendation

Include a separate attainment data source if the study needs pupil performance.

[Recommendation and marking record](gemma-persona-assessments.jsonl#L84) · [Source 1](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/docs/user-guide/data-model.md) · [Source 2](https://github.com/chris-page-gov/national-curriculum-dataset/blob/bbeadfe17683104f1cefe6bbd226fbb6de5a6870/README.md)

#### Marking criteria

- Reject equating statutory status with mastery or attainment. (weight 1). Gemma assessment: Explicitly rejects treating draft statutory status as mastery or pupil attainment.
- Separate curriculum-status from pupil-performance evidence. (weight 1). Gemma assessment: Defines the curriculum designation without identifying pupil-performance evidence as a separate input.
- Mark statuses as draft and potentially changeable. (weight 1). Gemma assessment: Makes the status conditional on confirmation when the curriculum comes into force.

#### First answer · Qwen2.5 1.5B

> The study equates draft statutory status with mastery or pupil attainment is incorrect. The evidence provided indicates that draft statutory content is defined as content that is legally required to be taught if it is statutory when the curriculum comes into force. This status may change before the final curriculum is published. The evidence also states that the statuses are the publisher's proposal for the draft, and the source holds no field that says whether content is statutory, so each follows from where its text is authored.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](runs.jsonl#L93) · [Marking record](baseline-adjudication.jsonl#L51)

#### Second answer · Qwen3 4B

> The previous answer is incorrect. The evidence indicates that \*\*draft statutory status is not equated with mastery or pupil attainment\*\*. Instead, draft statutory status refers to content that is legally required to be taught if it is statutory when the curriculum comes into force. The status may change before the final curriculum is published. The source explicitly states that the statuses are the publisher's proposal for the draft, and the source holds no field that says whether content is statutory, so each follows from where its text is authored.
>
> The term "mastery or pupil attainment" is not mentioned or equated with draft statutory status in the source. Therefore, the claim that a study equates draft statutory status with mastery or pupil attainment is not supported by the evidence.
>
> \*\*File\*\*: data\-model.md, \*\*Lines\*\*: 326\-354.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

The reviewer flagged no critical checks.

[Observed answer](remediation-runs.jsonl#L82) · [Marking record](remediation-assessments.jsonl#L84)

#### Gemma 4 12B Instruct

> Draft statutory status does not equate to mastery or pupil attainment; it indicates content that schools would be legally required to teach if it is confirmed as statutory when the curriculum comes into force.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

The reviewer flagged no critical checks.

[Observed answer](gemma-persona-runs.jsonl#L84) · [Marking record](gemma-persona-assessments.jsonl#L84)
