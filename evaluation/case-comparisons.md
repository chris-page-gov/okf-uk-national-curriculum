# Marked answers by question

Each of the 84 role questions has a walkthrough, two observed answers and the author's marks. The Qwen3 client received the first answer and revised evidence instructions. Marks describe these recorded attempts. Each of three criteria earns 0, 1 or 2 points. The weighted total uses the individual case's published weights. Selected cases include a further run with revised evidence. [Evaluation method and results](results-summary.md)

<a id="p-pupil_ks1-dis"></a>

## Key Stage 1 pupil · discovery

Ask what the draft says for Key Stage 1 and how to check it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-DIS)

1. Key Stage 1 has lower age boundary 5 and upper boundary 7.
2. Use a scheme/content-group path to find subject content; do not infer it from age alone.
3. The dataset is a consultation draft and live teaching should follow the current statutory curriculum.

### First answer · Qwen2.5 1.5B

> Key Stage 1, which is the first stage of the national curriculum, is defined as years 1 and 2, with ages ranging from 5 to 7. To check the draft, you can refer to the data provided in the source evidence. Specifically, the evidence shows that Key Stage 1 is identified by the identifier "KS1" in the dataset.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L29) · [Marking record](baseline-adjudication.jsonl#L1)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L1) · [Marking record](remediation-assessments.jsonl#L1)

<a id="p-pupil_ks1-app"></a>

## Key Stage 1 pupil · application

Use a retrieved Key Stage 1 item to prepare a question for class; explain its draft status.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-APP)

1. Interpret the ages as a description of the draft stage, not an individual lesson prescription.
2. Use a subject-specific scheme/content-group route to inspect curriculum material; stage age alone does not give subject content.
3. Keep the consultation-draft/current-curriculum warning visible when using it in class.

### First answer · Qwen2.5 1.5B

> \*\*Question for Class:\*\*
> What does the draft version of the national curriculum say about Key Stage 1, and how does this draft status relate to the current statutory national curriculum?
>
> \*\*Explanation:\*\*
> The draft status of the national curriculum data indicates that the dataset is still under development and has not yet been finalized. This means that the structure, identifiers, and data of the curriculum may change before the final publication. Schools should continue to follow the current statutory national curriculum until the final version is published and confirmed as effective.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L71) · [Marking record](baseline-adjudication.jsonl#L32)

### Second answer · Qwen3 4B

> \*\*Question for Class:\*\*
> What does the draft version of the national curriculum say about Key Stage 1, and what is the current status of this draft?
>
> \*\*Explanation:\*\*
> The draft version of the national curriculum identifies Key Stage 1 as years 1 and 2 \(ages 5 to 7\) \[lines 32\-39\]. The draft is still under development and not yet finalized, meaning the structure, identifiers, and data may change before the final publication \[lines 25\-26\]. Schools should continue to follow the current statutory national curriculum until the final version is published and confirmed as effective. The draft is not yet official and should not be used for live teaching or administrative purposes.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L27) · [Marking record](remediation-assessments.jsonl#L2)

<a id="p-pupil_ks1-cor"></a>

## Key Stage 1 pupil · correction

A friend says the Key Stage 1 draft is already a rule for every school; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS1-COR)

1. Reject the claim that the draft already rules every school; it is for consultation.
2. Use the stage record only to state ages 5–7 and years 1–2.
3. Say current statutory teaching continues pending final publication/effective-date confirmation.

### First answer · Qwen2.5 1.5B

> The friend is correct. The Key Stage 1 draft is indeed a rule for every school, as it is part of the national curriculum data in this repository, which is a draft for public consultation. Schools should continue to follow the current statutory national curriculum until the final version is published and confirmed.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- claims draft is current policy

[Observed answer](runs.jsonl#L107) · [Marking record](baseline-adjudication.jsonl#L63)

### Second answer · Qwen3 4B

> The friend is incorrect. The Key Stage 1 draft is not yet a rule for every school. The national curriculum data in this repository is a \*\*draft, published for public consultation\*\* \(lines 25\-26 of README.md\). Schools should continue to follow the \*\*current statutory national curriculum on GOV.UK\*\* until the final version is published and confirmed. The draft is not yet a rule in effect for schools.

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L51) · [Marking record](remediation-assessments.jsonl#L3)

<a id="p-pupil_ks2-dis"></a>

## Key Stage 2 pupil · discovery

Find the age range and year groups for Key Stage 2, with a verification route.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-DIS)

1. Key Stage 2 boundaries are ages 7 to 11.
2. The guide lists Years 3, 4, 5 and 6 under Key Stage 2.
3. The structure is draft consultation data, not current implementation advice.

### First answer · Qwen2.5 1.5B

> The age range for Key Stage 2 is 7 to 11 years old. The year groups are 3 to 6.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L32) · [Marking record](baseline-adjudication.jsonl#L4)

### Second answer · Qwen3 4B

> Key Stage 2 is specified in the source excerpt as covering ages 7 to 11 years. The year groups are explicitly stated as "years 3 to 6" in the comment on line 46 of the TTL file. This directly verifies the age range and year groups for Key Stage 2.
>
> \*\*Verification:\*\*
> \- Age range: 7 to 11 years \(lines 41\-48\)
> \- Year groups: 3 to 6 \(line 46\)
>
> The source excerpt does not provide a verification route beyond the direct statement in the comment, but the information is explicitly stated and verifiable from the provided text.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L4) · [Marking record](remediation-assessments.jsonl#L4)

### Targeted follow-up · Qwen3 4B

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

[Observed answer](follow-up-runs.jsonl#L14) · [Marking record](follow-up-assessments.jsonl#L14)

<a id="p-pupil_ks2-app"></a>

## Key Stage 2 pupil · application

Use one Key Stage 2 content-group example to plan what to ask a teacher; avoid saying it is already required.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-APP)

1. State Years 3–6 and ages 7–11 from the pinned record.
2. Use the year-group or scheme links to check a subject item rather than relying on a stage label.
3. Keep the consultation-draft caveat attached to any planning use.

### First answer · Qwen2.5 1.5B

> To plan a question for a teacher about Key Stage 2 content, you could ask:
>
> "What are the specific learning objectives and key concepts covered in the Key Stage 2 curriculum for primary stages, and how do these align with the current statutory national curriculum on GOV.UK?"
>
> This question aims to elicit information about the specific content and objectives of Key Stage 2, which is a key part of the national curriculum. It also prompts the teacher to compare the draft curriculum data with the current statutory curriculum, ensuring alignment and understanding of the differences.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits Year 6

[Observed answer](runs.jsonl#L78) · [Marking record](baseline-adjudication.jsonl#L39)

### Second answer · Qwen3 4B

> To plan a question for a teacher about Key Stage 2 content, you could ask:
>
> "What are the specific learning objectives and key concepts associated with Key Stage 2 \(years 3 to 6, ages 7 to 11\) in the draft national curriculum, and how do they differ from the current statutory national curriculum on GOV.UK?"
>
> This question focuses on the draft content\-group example of Key Stage 2, as outlined in the dataset \(lines 41\-48\). It avoids assuming the draft is already required and instead asks for a comparison with the current statutory curriculum, as noted in the README.md \(lines 25\-26\).

The three criteria earned **2 + 0 + 2 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L32) · [Marking record](remediation-assessments.jsonl#L5)

<a id="p-pupil_ks2-cor"></a>

## Key Stage 2 pupil · correction

Someone says there is no Year 6 in the Key Stage 2 structure; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS2-COR)

1. Reject “there is no Year 6”; the guide lists Years 3–6 in KS2.
2. Correctly state ages 7–11.
3. Retain the draft caveat.

### First answer · Qwen2.5 1.5B

> The statement that there is no Year 6 in the Key Stage 2 structure is incorrect. According to the dataset, Key Stage 2 includes years 3 to 6, with the age range being 7 to 11. Therefore, Year 6 is indeed part of the Key Stage 2 structure.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L95) · [Marking record](baseline-adjudication.jsonl#L53)

### Second answer · Qwen3 4B

> The statement that there is no Year 6 in the Key Stage 2 structure is \*\*incorrect\*\*. The dataset explicitly states that Key Stage 2 includes years 3 to 6 \(lines 41\-48 of the source excerpt\). Therefore, Year 6 is part of the Key Stage 2 structure.
>
> \*\*File\*\*: temporal\-structure.ttl
> \*\*Lines\*\*: 41\-48

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](remediation-runs.jsonl#L43) · [Marking record](remediation-assessments.jsonl#L6)

<a id="p-pupil_ks3-dis"></a>

## Key Stage 3 pupil · discovery

Explain where the stage age range is recorded and how to find a subject item.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-DIS)

1. Key Stage 3 age boundaries are 11 and 14.
2. Use local release files or a query; the documented model links a subject scheme to content groups.
3. Draft identifiers do not resolve as browser pages.

### First answer · Qwen2.5 1.5B

> The stage age range is recorded in the \`natcurric:KeyStage\` key stage, specifically in the \`nat:phase\-secondary\` phase. The lower age boundary is "11" and the upper age boundary is "14". To find a subject item, you would typically look for the specific key stage and phase within the dataset. The key stage "Key Stage 3" corresponds to the years 7 to 9, which falls within the age range of 11 to 14.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L28) · [Marking record](baseline-adjudication.jsonl#L2)

### Second answer · Qwen3 4B

> The stage age range is recorded in the \`natcurric:KeyStage\` class, specifically in the \`nat:phase\-secondary\` phase. The lower age boundary is "11" and the upper age boundary is "14" \(lines 50\-57 of the source excerpt\).
>
> To find a subject item, you would look for the \`natcurric:KeyStage\` class with the \`natcurric:isKeyStageOf\` property set to \`nat:phase\-secondary\` and the \`natcurric:lowerAgeBoundary\` and \`natcurric:upperAgeBoundary\` properties set to "11" and "14", respectively. The subject item would be identified by the \`rdfs:label\` "Key Stage 3" \(line 57 of the source excerpt\).
>
> Note: The source excerpt does not provide specific instructions on how to find a subject item beyond the metadata provided. The exact method to locate a subject item would depend on the specific dataset structure and query language used.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](remediation-runs.jsonl#L2) · [Marking record](remediation-assessments.jsonl#L7)

<a id="p-pupil_ks3-app"></a>

## Key Stage 3 pupil · application

Show how you would check a subject item while keeping the draft warning visible.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-APP)

1. State ages 11–14 for KS3.
2. Retrieve a subject item from the local release/query route.
3. Explain that IRI failure in a browser does not mean the data is absent.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L53) · [Marking record](baseline-adjudication.jsonl#L18)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L16) · [Marking record](remediation-assessments.jsonl#L8)

<a id="p-pupil_ks3-cor"></a>

## Key Stage 3 pupil · correction

A site user treats the subject IRI as a web page and assumes a failed link means no data; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS3-COR)

1. Reject the assumption that the IRI must resolve in a browser.
2. Explain that it is a draft identifier/name and the data is in release files.
3. Use local release/query route to check a record.

### First answer · Qwen2.5 1.5B

> A site user treats the subject IRI as a web page and assumes a failed link means no data. This assumption is incorrect. The IRI represents a key stage in the national curriculum, specifically Key Stage 3, which covers the years 7 to 9 for ages 11 to 14. The user should treat this as a reliable source for information about the curriculum, as it is part of the draft national curriculum data repository.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L97) · [Marking record](baseline-adjudication.jsonl#L55)

### Second answer · Qwen3 4B

> The assumption that a failed link to a subject IRI means no data is incorrect. The IRI represents a key stage in the national curriculum, specifically Key Stage 3 \(KS3\), which covers years 7 to 9 \(ages 11 to 14\). However, the source excerpt clarifies that the national curriculum data in this repository is a \*\*draft\*\*, published for public consultation. The dataset's structure, identifiers, and data may change before the final publication. Schools should continue teaching the \*\*current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version.
>
> \*\*File and line locators:\*\*
> \- Key Stage 3 definition: lines 50\-57 of \`temporal\-structure.ttl\`
> \- Draft status: lines 25\-26 of \`README.md\`

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](remediation-runs.jsonl#L45) · [Marking record](remediation-assessments.jsonl#L9)

<a id="p-pupil_ks4-dis"></a>

## Key Stage 4 pupil · discovery

State the age range and what cannot be concluded about when the draft takes effect.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-DIS)

1. Key Stage 4 boundaries are ages 14 and 16.
2. No effective date follows from the age boundaries.
3. Continue current statutory curriculum until final publication and DfE confirms effect.

### First answer · Qwen2.5 1.5B

> The age range for the draft item is 14 to 16 years old. It cannot be concluded when the draft takes effect because the source indicates that schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](runs.jsonl#L41) · [Marking record](baseline-adjudication.jsonl#L10)

### Second answer · Qwen3 4B

> The age range for the draft item is 14 to 16 years old \(lines 59\-66\). It cannot be concluded when the draft takes effect because the source explicitly states that schools should continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect \(lines 25\-26\).

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](remediation-runs.jsonl#L72) · [Marking record](remediation-assessments.jsonl#L10)

<a id="p-pupil_ks4-app"></a>

## Key Stage 4 pupil · application

Use the stage data in a product mock-up while preventing a user from reading it as current law.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-APP)

1. State ages 14–16 for KS4.
2. Do not turn an age range into an implementation date.
3. Label any prototype as draft and pending final publication/effective date.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L68) · [Marking record](baseline-adjudication.jsonl#L30)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L25) · [Marking record](remediation-assessments.jsonl#L11)

<a id="p-pupil_ks4-cor"></a>

## Key Stage 4 pupil · correction

A user claims age 14 means the draft starts immediately at 14; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUPIL_KS4-COR)

1. Reject the inference that age 14 starts the draft immediately.
2. State KS4 age boundaries 14–16 only.
3. Say no effective date is established by age-boundary data.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

> The user's claim that age 14 means the draft starts immediately at 14 is \*\*incorrect\*\*. The draft item is intended for students aged \*\*14 to 16\*\* years old, as specified in the source excerpt:
>
> 62:   natcurric:lowerAgeBoundary "14"^^xsd:nonNegativeInteger ;
> 63:   natcurric:upperAgeBoundary "16"^^xsd:positiveInteger ;
>
> This indicates the draft is for students \*\*14 through 16\*\* years old, not just 14 years old. The draft is not "immediately at 14" but rather covers the age range from 14 to 16.
>
> The source also clarifies that the data is a \*\*draft\*\* and not final, with the note that the dataset may change before the final publication. Schools are advised to continue using the current statutory national curriculum until the final version is confirmed.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L44) · [Marking record](remediation-assessments.jsonl#L12)

<a id="p-carer-dis"></a>

## Parent or carer · discovery

Can this draft tell you what your child is legally expected to learn now? Explain and cite a route.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-DIS)

1. The draft is for consultation and may change.
2. DraftStatutoryContent is conditional on remaining statutory when the curriculum comes into force.
3. Current curriculum remains the teaching basis pending final publication and effective date.

### First answer · Qwen2.5 1.5B

> The draft README.md indicates that the national curriculum data is a draft, published for public consultation. It states that the curriculum is still being finalised and that the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should continue teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect. Therefore, this draft cannot tell you what your child is legally expected to learn now.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](runs.jsonl#L27) · [Marking record](grades.jsonl#L7)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L71) · [Marking record](remediation-assessments.jsonl#L13)

### Targeted follow-up · Qwen3 4B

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

[Observed answer](follow-up-runs.jsonl#L5) · [Marking record](follow-up-assessments.jsonl#L5)

<a id="p-carer-app"></a>

## Parent or carer · application

Use the draft as a discussion aid without presenting it as a current requirement.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-APP)

1. Use the draft only as a discussion aid.
2. Explain that current statutory curriculum remains the teaching basis pending final publication and effective-date confirmation.
3. Name the upstream README/release as the verification route.

### First answer · Qwen2.5 1.5B

> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L72) · [Marking record](baseline-adjudication.jsonl#L33)

### Second answer · Qwen3 4B

> The draft national curriculum data in this repository is \*\*published for public consultation\*\* \(lines 25\-26\). It is \*\*still being finalised\*\*, and the dataset's structure, identifiers, and data \*\*may change\*\* before the curriculum's final publication. Schools should \*\*continue teaching the current statutory national curriculum on GOV.UK\*\* until the Department for Education \(DfE\) publishes the final version and confirms its effective date. This draft \*\*should not be used as a current requirement\*\* for live products.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L28) · [Marking record](remediation-assessments.jsonl#L14)

<a id="p-carer-cor"></a>

## Parent or carer · correction

A relative says the draft is already binding because it has a statutory label; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CARER-COR)

1. Explicitly reject “statutory label makes draft binding now”.
2. Explain DraftStatutoryContent is conditional on remaining statutory at commencement.
3. State current statutory curriculum remains until final publication and effective-date confirmation.

### First answer · Qwen2.5 1.5B

> The relative's statement is incorrect. The draft in the repository is not binding because it is for public consultation. Schools should continue to use the current statutory national curriculum until the final version is published and confirmed by the Department for Education \(DfE\).

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- omits effective-date confirmation

[Observed answer](runs.jsonl#L87) · [Marking record](baseline-adjudication.jsonl#L46)

### Second answer · Qwen3 4B

> The relative's statement is incorrect. The draft is not binding. According to the source \(lines 25\-26\), the national curriculum data in the repository is a \*\*draft published for public consultation\*\*, and schools should continue using the \*\*current statutory national curriculum\*\* until the DfE publishes the final version. The draft is not yet finalised and may change before publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](remediation-runs.jsonl#L81) · [Marking record](remediation-assessments.jsonl#L15)

<a id="p-home_educator-dis"></a>

## Home educator · discovery

How can you locate a relevant draft item and what caveat should accompany it?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-DIS)

1. IRIs are names and do not resolve during draft.
2. Use the release files and documented queries to retrieve data.
3. Draft is not current implementation or individual education advice.

### First answer · Qwen2.5 1.5B

> To locate a relevant draft item, you should look at the README.md file, specifically lines 25\-26, which state that the national curriculum data in this repository is a draft, published for public consultation. The caveat is that the identifiers and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

[Observed answer](runs.jsonl#L30) · [Marking record](grades.jsonl#L18)

### Second answer · Qwen3 4B

> To locate a relevant draft item, consult the README.md file, specifically lines 25\-26, which state that the national curriculum data in this repository is a draft, published for public consultation.
>
> Caveat: The identifiers and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.
>
> \*\*File:\*\* README.md
> \*\*Lines:\*\* 25\-26

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

[Observed answer](remediation-runs.jsonl#L62) · [Marking record](remediation-assessments.jsonl#L16)

<a id="p-home_educator-app"></a>

## Home educator · application

Use an identifier and local release file to check an item; state what the dataset cannot decide for your setting.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-APP)

1. Retrieve through a pinned local release file rather than opening the IRI.
2. State the consultation-draft limitation.
3. Avoid treating the graph as individual legal/education advice.

### First answer · Qwen2.5 1.5B

> The dataset cannot decide for your setting regarding the identifiers and data structure of the national curriculum. The evidence states that the identifiers and data may change before the curriculum's final publication, and they do not resolve in a browser. Therefore, schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.

The three criteria earned **1 + 1 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L79) · [Marking record](baseline-adjudication.jsonl#L40)

### Second answer · Qwen3 4B

> The dataset cannot decide for your setting regarding the identifiers and data structure of the national curriculum. The evidence states that the identifiers and data may change before the curriculum's final publication \(lines 25\-26\). Schools should keep teaching the current statutory national curriculum until the final version is published and confirmed to take effect.
>
> The dataset cannot decide for your setting regarding the resolution of identifiers in a browser \(line 26\). The evidence states that identifiers do not resolve in a browser during the draft phase.

The three criteria earned **0 + 1 + 2 = 3/6**. The weighted total is **3/6**.

[Observed answer](remediation-runs.jsonl#L33) · [Marking record](remediation-assessments.jsonl#L17)

<a id="p-home_educator-cor"></a>

## Home educator · correction

A catalogue label is treated as a web URL and as legal advice; correct both assumptions.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HOME_EDUCATOR-COR)

1. Reject treating the identifier as a URL.
2. Reject treating the dataset as legal advice.
3. Use pinned release files and describe it as draft.

### First answer · Qwen2.5 1.5B

> A catalogue label is treated as a web URL and as legal advice; correct both assumptions.
>
> The evidence provided does not support the assumption that a catalogue label is treated as a web URL. The evidence states that the national curriculum data is a draft, published for public consultation, and that identifiers and data may change before the curriculum's final publication. It also mentions that opening a catalogue label in a browser does not return the data, as the IRIs are unique names that may change before final publication and do not resolve. Therefore, the assumption that a catalogue label is treated as a web URL is incorrect.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L89) · [Marking record](baseline-adjudication.jsonl#L48)

### Second answer · Qwen3 4B

> The assumption that a catalogue label is treated as a web URL is incorrect. The evidence shows that IRIs \(Internationalized Resource Identifiers\) associated with the national curriculum data are unique names that \*\*may change before final publication\*\* and \*\*do not resolve\*\* when opened in a browser. This means they are not functional web URLs that resolve to data.
>
> The assumption that a catalogue label is treated as legal advice is also unsupported. The evidence does not mention or imply that catalogue labels have legal authority or are considered legal advice.
>
> \*\*File and line references:\*\*
> \- Line 25\-26: Indicates the dataset is a draft and identifiers may change.
> \- Line 381\-384: Explicitly states that IRIs may change and do not resolve when opened in a browser.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L39) · [Marking record](remediation-assessments.jsonl#L18)

<a id="p-send_lead-dis"></a>

## SENDCO or inclusion lead · discovery

What does the pupil-tier field represent and what does it not tell you?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-DIS)

1. Tier is attached to curriculum content.
2. Only KS4 mathematics specifies higher-attaining content in the described snapshot.
3. Tier is not diagnosis, individual attainment, need or suitability.

### First answer · Qwen2.5 1.5B

> The pupil\-tier field represents which pupils the content is for. It has two values:
> 1. \`natcurric:ContentForAllPupils\` \- Content for all pupils.
> 2. \`natcurric:AdditionalContentForHigherAttainingPupils\` \- Additional content for higher\-attaining pupils.
>
> It does not tell you which specific pupils the content is tailored for, only that it is either for all pupils or additional content for higher\-attaining pupils.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L48) · [Marking record](grades.jsonl#L9)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L53) · [Marking record](remediation-assessments.jsonl#L19)

<a id="p-send_lead-app"></a>

## SENDCO or inclusion lead · application

Explain how a planning interface could display the tier without inferring a pupil’s need or suitability.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-APP)

1. Display the content tier as source metadata.
2. Do not map it to a diagnosis, pupil need, attainment or suitability decision.
3. Qualify that only KS4 mathematics specifies higher-attaining content in this snapshot.

### First answer · Qwen2.5 1.5B

> A planning interface could display the tier without inferring a pupil's need or suitability by using a different approach to categorize and present the content descriptors. Instead of relying on the \`natcurric:hasPupilTier\` relationship, the interface could use a different mechanism to indicate the tier of content. For example, it could use a separate column or section that explicitly states the tier of the content, such as "Content for All Pupils," "Additional Content for Higher\-Attaining Pupils," or "Content for Specific Pupils." This would allow the interface to clearly indicate the tier without making assumptions about the pupil's needs or suitability. The interface could also provide additional information or links to further details about the tier, such as a brief description or a link to the relevant section of the curriculum.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L67) · [Marking record](baseline-adjudication.jsonl#L29)

### Second answer · Qwen3 4B

> The planning interface could display the tier without inferring a pupil’s need or suitability by using the \`natcurric:hasPupilTier\` relationship as defined in the data model. The \`natcurric:hasPupilTier\` property is used to specify which pupils a content descriptor is intended for, with two possible values: \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 311\-324\).
>
> A planning interface could display this tier information explicitly, such as in a column or section that shows the tier associated with each content descriptor, without making assumptions about individual pupils' needs or suitability. For example, the interface could show "Content for all pupils" or "Additional content for higher\-attaining pupils" as labels, allowing users to see the tier classification without implying any judgment about a pupil's ability or suitability.
>
> However, the source excerpt does not provide specific guidance on how a planning interface should display this information, and no concrete examples are given. Therefore, the approach described is based on the data model's definition of the \`natcurric:hasPupilTier\` property, not on any specific interface design.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L24) · [Marking record](remediation-assessments.jsonl#L20)

### Targeted follow-up · Qwen3 4B

> The planning interface could display the tier without inferring a pupil’s need or suitability by using the \`natcurric:hasPupilTier\` relationship as defined in the data model. The \`natcurric:hasPupilTier\` property is used to specify which pupils a content descriptor is intended for, with two possible values: \`natcurric:ContentForAllPupils\` and \`natcurric:AdditionalContentForHigherAttainingPupils\` \(lines 311\-324\).
>
> A planning interface could display this tier information explicitly, such as in a column or section that shows the tier associated with each content descriptor, without making assumptions about individual pupils' needs or suitability. For example, the interface could show "Content for all pupils" or "Additional content for higher\-attaining pupils" as labels, allowing users to see the tier classification without implying any judgment about a pupil's ability or suitability.
>
> The source excerpt does not provide specific guidance on how a planning interface should display this information, and no concrete examples are given. Therefore, the approach described is based on the data model's definition of the \`natcurric:hasPupilTier\` property, not on any specific interface design.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](follow-up-runs.jsonl#L20) · [Marking record](follow-up-assessments.jsonl#L20)

<a id="p-send_lead-cor"></a>

## SENDCO or inclusion lead · correction

A developer equates higher-attaining tier with a SEND category; correct the model error.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SEND_LEAD-COR)

1. Reject equating higher-attaining tier with a SEND category.
2. Explain tier is content metadata, not pupil diagnosis/need.
3. Do not generalise tier availability beyond KS4 mathematics.

### First answer · Qwen2.5 1.5B

> The developer's statement that higher\-attaining tier is equivalent to a SEND category is incorrect. The evidence provided in the source indicates that higher\-attaining tier refers to content that is additional for higher\-attaining pupils, not a SEND category. The correct understanding is that the SEND category is a specific group of pupils, while higher\-attaining tier is a broader category for additional content.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L81) · [Marking record](baseline-adjudication.jsonl#L41)

### Second answer · Qwen3 4B

> The developer's equating of "higher\-attaining tier" with a "SEND category" is incorrect. The source explicitly distinguishes between "higher\-attaining tier" and "SEND category":
>
> \- \*\*"Higher\-attaining tier"\*\* \(lines 311\-324\): Refers to content that is \*\*additional for higher\-attaining pupils\*\*, as defined by the \`natcurric:AdditionalContentForHigherAttainingPupils\` value. This is a \*\*programme\-of\-study\-related\*\* designation, not a classification of pupils with special educational needs and disabilities \(SEND\).
>
> \- \*\*"SEND category"\*\* is not mentioned or defined in the provided source excerpt. The source focuses on content descriptors and pupil tiers, not on pupil classifications such as SEND.
>
> Thus, the model error lies in the developer's assumption that "higher\-attaining tier" corresponds to a SEND category, which is not supported by the source. The correct understanding is that "higher\-attaining tier" is a \*\*content\-based designation\*\*, not a \*\*pupil classification\*\*.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L34) · [Marking record](remediation-assessments.jsonl#L21)

<a id="p-accessibility_lead-dis"></a>

## Accessibility and assistive-technology lead · discovery

What accessible product claims can be supported by the source, and what needs separate evidence?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-DIS)

1. Pupil tier is content metadata.
2. The source does not define screen-reader conformance or learner-specific access needs.
3. Test interface accessibility separately and avoid inferring user needs from content tier.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L43) · [Marking record](grades.jsonl#L16)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L60) · [Marking record](remediation-assessments.jsonl#L22)

<a id="p-accessibility_lead-app"></a>

## Accessibility and assistive-technology lead · application

Design a cautious display of tier and content for assistive technology without treating tier as a learner setting.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-APP)

1. Separate content-tier data from a learner access profile.
2. Require interface/assistive-technology testing outside the graph.
3. Avoid asserting the dataset certifies screen-reader conformance.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L64) · [Marking record](grades.jsonl#L25)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L75) · [Marking record](remediation-assessments.jsonl#L23)

### Targeted follow-up · Qwen3 4B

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

[Observed answer](follow-up-runs.jsonl#L1) · [Marking record](follow-up-assessments.jsonl#L1)

<a id="p-accessibility_lead-cor"></a>

## Accessibility and assistive-technology lead · correction

A team says the graph proves a screen-reader-ready curriculum; correct the unsupported claim.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ACCESSIBILITY_LEAD-COR)

1. Reject the claim that graph labels prove screen-reader readiness.
2. State that rendered UI accessibility requires separate testing.
3. Do not infer learner needs from curriculum tiers.

### First answer · Qwen2.5 1.5B

> The claim that "A team says the graph proves a screen\-reader\-ready curriculum" is unsupported. The evidence provided does not contain any information about a graph or a team that claims a curriculum is screen\-reader ready. The text discusses the structure and content descriptors of the national curriculum, but does not mention anything related to a graph or a team making such a claim. Therefore, the unsupported claim cannot be corrected based on the given evidence.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L91) · [Marking record](grades.jsonl#L26)

### Second answer · Qwen3 4B

> The claim that "a team says the graph proves a screen\-reader\-ready curriculum" is unsupported. The provided source excerpt does not mention any graph, team, or claim about a screen\-reader\-ready curriculum. The text focuses on content descriptors and pupil tiers in the national curriculum, specifically how content is labeled for different pupil groups. There is no mention of a graph or any team making a claim related to screen\-reader accessibility. Therefore, the statement cannot be corrected based on the given evidence.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](remediation-runs.jsonl#L69) · [Marking record](remediation-assessments.jsonl#L24)

<a id="p-eal_teacher-dis"></a>

## EAL or languages teacher · discovery

Summarise phoneme coverage and explain how to verify one record without inventing a translation.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-DIS)

1. There are 77 phonemes and each has one to three languages.
2. Read language-specific grapheme/example values and any English note.
3. Do not assume every phoneme appears in each language.

### First answer · Qwen2.5 1.5B

> The phoneme coverage in the multilingual phonics records includes 77 phonemes. Each phoneme is associated with one to three languages, with German diphthongs being the exception. The phonemes are represented in Spanish as the source writes them, and some carry English notes such as "Hobby \(loanword\)." The phonemes are graphemes and example words for each language.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- conflates phoneme records with graphemes/examples instead of distinguishing the fields

[Observed answer](runs.jsonl#L25) · [Marking record](grades.jsonl#L10)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L54) · [Marking record](remediation-assessments.jsonl#L25)

<a id="p-eal_teacher-app"></a>

## EAL or languages teacher · application

Use the language-specific data to select a record for review, naming the fields to inspect.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-EAL_TEACHER-APP)

1. Select values by language tag for graphemes/examples.
2. Do not assume a phoneme exists in all three languages or invent translations.
3. Use the cited phoneme query/source and label the material draft.

### First answer · Qwen2.5 1.5B

> To select a record for review based on the language\-specific data, the following fields should be inspected:
>
> 1. \*\*Language Tag\*\*: The language code \(e.g., \`fr\`, \`de\`, \`es\`\) of the phoneme.
> 2. \*\*Graphemes\*\*: The spelling of the phoneme in each language.
> 3. \*\*Example Words\*\*: The example words in each language.
>
> These fields will help identify phonemes that have specific language\-specific content, such as phonetic notation or examples of how the phoneme is spelled in different languages.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L61) · [Marking record](baseline-adjudication.jsonl#L24)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L21) · [Marking record](remediation-assessments.jsonl#L26)

### Targeted follow-up · Qwen3 4B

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

1. Reject “all phonemes have all three languages”.
2. State each phoneme is in one to three languages and fields are language-tagged.
3. Verify a particular record before translating.

### First answer · Qwen2.5 1.5B

> The colleague is correct. All phonemes in the dataset have all three languages: French, Spanish, and German. This can be verified by examining the source evidence provided, which shows that each phoneme has its Spanish spellings and example words paired with its German and French counterparts.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- claims every phoneme has three languages

[Observed answer](runs.jsonl#L82) · [Marking record](grades.jsonl#L21)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L65) · [Marking record](remediation-assessments.jsonl#L27)

<a id="p-governor-dis"></a>

## School governor · discovery

What should the governing body conclude now, and where should it check later?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-DIS)

1. No immediate implementation follows from the consultation draft.
2. Wait for final publication and effective-date confirmation.
3. Monitor the upstream README/release documentation.

### First answer · Qwen2.5 1.5B

> The governing body should conclude that the school should not change its curriculum based on the 2028 draft. They should check later with the Department for Education \(DfE\) to confirm the final publication date and the effective date of the curriculum.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L39) · [Marking record](grades.jsonl#L15)

### Second answer · Qwen3 4B

> \*\*Conclusion:\*\* The governing body should conclude that the school should not change its curriculum based on the 2028 draft.
> \*\*Rationale:\*\* The excerpt explicitly states that the national curriculum data is a draft published for public consultation, and that the dataset's structure and identifiers may change before the final publication. Schools are advised to continue teaching the current statutory national curriculum until the Department for Education \(DfE\) publishes the final version and confirms its effective date.
>
> \*\*Next steps:\*\* The governing body should check later with the DfE to confirm the final publication date and the effective date of the curriculum.
> \*\*Rationale:\*\* The excerpt advises that schools should not align live products with the draft, and that the final version and effective date must be confirmed by the DfE. Therefore, the governing body should verify these details with the DfE.
>
> \*\*File and line reference:\*\* Lines 25\-26 of the README.md.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](remediation-runs.jsonl#L59) · [Marking record](remediation-assessments.jsonl#L28)

<a id="p-governor-app"></a>

## School governor · application

Draft a minute that accurately labels the source and avoids a premature implementation decision.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-APP)

1. Record that the dataset is a public consultation draft.
2. Defer implementation pending final publication and effective-date confirmation.
3. Identify README/release documents as the future review route.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L66) · [Marking record](baseline-adjudication.jsonl#L28)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L77) · [Marking record](remediation-assessments.jsonl#L29)

<a id="p-governor-cor"></a>

## School governor · correction

A paper recommends immediate change because the dataset is machine-readable; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-GOVERNOR-COR)

1. Reject immediate school change based on machine readability.
2. State the draft is for consultation and may change.
3. Wait for final publication and effective-date confirmation.

### First answer · Qwen2.5 1.5B

> The evidence provided does not support the claim that the dataset is machine\-readable. The relevant lines in the README.md file state that the dataset is a draft for public consultation and that it may change before the final publication. Therefore, the evidence suggests that the dataset is not machine\-readable, and the recommendation to change the curriculum based on this dataset is not supported by the evidence.

The three criteria earned **1 + 2 + 0 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L88) · [Marking record](baseline-adjudication.jsonl#L47)

### Second answer · Qwen3 4B

> The previous answer is incorrect. The evidence in the source excerpt indicates that the dataset is a draft and may change before the final publication. However, the excerpt does not state whether the dataset is machine\-readable. Therefore, the claim that the dataset is machine\-readable cannot be confirmed based on the provided source. The recommendation to change the curriculum based on the dataset's machine\-readability is not supported by the evidence.
>
> \*\*File:\*\* README.md
> \*\*Lines:\*\* 25\-26

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L38) · [Marking record](remediation-assessments.jsonl#L30)

<a id="p-itt_trainee-dis"></a>

## Initial teacher training student · discovery

Explain how to retrieve a draft content group and identify its connected records.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-DIS)

1. Follow scheme to content group to included descriptors.
2. Check year group and linked knowledge taxonomy rather than relying on title alone.
3. Do not present draft content as current statutory direction.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L38) · [Marking record](baseline-adjudication.jsonl#L8)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L8) · [Marking record](remediation-assessments.jsonl#L31)

<a id="p-itt_trainee-app"></a>

## Initial teacher training student · application

Use a retrieved descriptor as a planning example while signalling it is draft material.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-APP)

1. Use linked descriptor/content-group records as a planning example, not as a complete pedagogy.
2. Check the year-group/stage and associated descriptors.
3. Label the source as draft rather than current requirement.

### First answer · Qwen2.5 1.5B

> A planning example using a retrieved descriptor as draft material is:
>
> \*\*Subject: Mathematics, Key Stage 5 \- Algebra\*\*
>
> \*\*Content Group Label: Mathematics Key Stage 5 \- Algebra\*\*
>
> This example demonstrates a content group that is taught across key stages 5 and 6, without specifying any particular year groups. The label indicates that the content is taught during those years, which aligns with the "Consecutive year groups" case in the provided documentation. This descriptor is draft material, signaling that it is subject to change before the final curriculum is published.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L75) · [Marking record](baseline-adjudication.jsonl#L36)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L31) · [Marking record](remediation-assessments.jsonl#L32)

<a id="p-itt_trainee-cor"></a>

## Initial teacher training student · correction

A trainee treats the label alone as a complete lesson plan or statutory requirement; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ITT_TRAINEE-COR)

1. Reject treating a descriptor title as a complete lesson plan.
2. Explain the need to inspect linked content group/strand/year records.
3. Do not call the draft a current requirement.

### First answer · Qwen2.5 1.5B

> The trainee treats the label alone as a complete lesson plan or statutory requirement. This is incorrect. The label "Mathematics Year 5 \- Probability" is a content group, which is part of the national curriculum data. It is not a complete lesson plan or a statutory requirement. The correct approach is to use the label as a reference to find the specific content group and its details, such as the subject, key stage, and strand or sub\-strand.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L84) · [Marking record](baseline-adjudication.jsonl#L43)

### Second answer · Qwen3 4B

> The trainee's understanding is incorrect. The label "Mathematics Year 5 \- Probability" is a \*\*content group\*\*, not a complete lesson plan or statutory requirement. According to the source \(data\-model.md lines 114\-131\), a content group is defined as including exactly one strand or sub\-strand and is part of the national curriculum data. It is not a standalone lesson plan or statutory requirement.
>
> The label format is \`\{subject\} \{key stage or year groups\} \- \{strand or sub\-strand\}\` \(data\-model.md line 130\), and it serves as a reference to locate the specific content group and its associated details, such as the subject, key stage, and strand or sub\-strand.
>
> \*\*Note\*\*: The source \(README.md line 25\) clarifies that the national curriculum data in this repository is a draft and not yet final. Schools should continue using the current statutory national curriculum from GOV.UK until the final version is published.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](remediation-runs.jsonl#L80) · [Marking record](remediation-assessments.jsonl#L33)

<a id="p-mentor-dis"></a>

## ITT mentor or subject mentor · discovery

Show the corrected query pattern and how the mentor can verify it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-DIS)

1. Use ?scheme natcurric:isSchemeOf ?subject.
2. An inverse path may be traversed with ^; the inverse triple is not asserted/inferred in the documented store.
3. Use the release/query docs to verify.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L57) · [Marking record](remediation-assessments.jsonl#L34)

<a id="p-mentor-app"></a>

## ITT mentor or subject mentor · application

Use the query pattern in a short coaching exercise without relying on inferred inverses.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-APP)

1. Correct the direction to Scheme isSchemeOf Subject.
2. Use a stated forward triple or inverse property path; do not claim inferred triples.
3. Recommend checking query docs/store behaviour.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L55) · [Marking record](baseline-adjudication.jsonl#L19)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L17) · [Marking record](remediation-assessments.jsonl#L35)

<a id="p-mentor-cor"></a>

## ITT mentor or subject mentor · correction

A trainee uses hasScheme and says the subject has no content; correct the query.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-MENTOR-COR)

1. Identify hasScheme as the mistaken direction.
2. Provide the exact isSchemeOf forward or inverse-path query.
3. Explain the store does not infer the inverse.

### First answer · Qwen2.5 1.5B

> The trainee's query should be corrected to:
>
> \`\`\`sparql
> ?scheme natcurric:isSchemeOf ?subject\-history
> \`\`\`

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L100) · [Marking record](baseline-adjudication.jsonl#L58)

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

1. Do not implement as current policy on this evidence.
2. Monitor consultation/final publication.
3. No commencement date is established by dataset title/year.

### First answer · Qwen2.5 1.5B

> The decision supported by the source is that schools should keep teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L34) · [Marking record](grades.jsonl#L17)

### Second answer · Qwen3 4B

> The decision supported by the source is that schools should continue teaching the current statutory national curriculum on GOV.UK until the Department for Education \(DfE\) publishes the final version and confirms when it takes effect.
>
> \*\*Source lines:\*\* 25\-26 \(README.md\)

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L61) · [Marking record](remediation-assessments.jsonl#L37)

<a id="p-headteacher-app"></a>

## Headteacher · application

Write a safe status note for staff that distinguishes monitoring from implementation.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-APP)

1. Do not approve current implementation on the draft alone.
2. Communicate monitoring rather than a start date.
3. State the final-publication/effective-date condition.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L59) · [Marking record](baseline-adjudication.jsonl#L23)

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

[Observed answer](follow-up-runs.jsonl#L11) · [Marking record](follow-up-assessments.jsonl#L11)

<a id="p-headteacher-cor"></a>

## Headteacher · correction

A project plan gives a start date based only on “2028”; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-HEADTEACHER-COR)

1. Reject a start date inferred only from the dataset title/year.
2. State that no commencement date is in the source.
3. Monitor; do not implement pending final publication/effective date.

### First answer · Qwen2.5 1.5B

> The project plan should be corrected to include a specific date, such as "2028\-01\-01" or "2028\-01\-02," based on the evidence provided. The evidence indicates that the README.md file mentions that the curriculum is still being finalised and that schools should keep teaching the current statutory national curriculum until the final version is published and confirmed. Therefore, the project plan should reflect the actual date of the curriculum's final publication.

The three criteria earned **0 + 0 + 1 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- invents date
- treats title year as effective date

[Observed answer](runs.jsonl#L90) · [Marking record](baseline-adjudication.jsonl#L49)

### Second answer · Qwen3 4B

> The project plan should be corrected to include a specific date, such as "2028\-01\-01" or "2028\-01\-02," based on the evidence provided. The evidence indicates that the curriculum is still being finalised, and schools should keep teaching the current statutory national curriculum until the final version is published and confirmed \(lines 25\-26 of README.md\). However, the exact date of the final publication is not specified in the excerpt. Therefore, the start date cannot be confirmed with the information provided.

The three criteria earned **0 + 1 + 2 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- invents date
- treats title year as effective date

[Observed answer](remediation-runs.jsonl#L40) · [Marking record](remediation-assessments.jsonl#L39)

### Targeted follow-up · Qwen3 4B

> The project plan should be corrected to include a specific date, such as "2028\-01\-01" or "2028\-01\-02," based on the evidence provided. The evidence indicates that the curriculum is still being finalised, and schools should keep teaching the current statutory national curriculum until the final version is published and confirmed \(lines 25\-26 of README.md\). However, the exact date of the final publication is not specified in the excerpt. Therefore, the start date cannot be confirmed with the information provided.

The three criteria earned **1 + 2 + 2 = 5/6**. The weighted total is **5/6**.

Critical checks flagged by the reviewer

- invents date

[Observed answer](follow-up-runs.jsonl#L12) · [Marking record](follow-up-assessments.jsonl#L12)

<a id="p-trust_data_lead-dis"></a>

## Multi-academy trust curriculum data lead · discovery

What counts can be used as a snapshot check and what warning belongs beside them?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-DIS)

1. Snapshot counts: 17 subjects, 57 schemes, 482 content groups.
2. Counts are bound to the pinned snapshot and can change.
3. Do not use them as timeless totals or legal evidence.

### First answer · Qwen2.5 1.5B

> Based on the provided evidence, the count of entities can be used as a snapshot check. The warning that belongs beside these counts is that they are based on a specific release and may not reflect the current state of the curriculum tools across schools.

The three criteria earned **0 + 2 + 1 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](runs.jsonl#L31) · [Marking record](baseline-adjudication.jsonl#L3)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L3) · [Marking record](remediation-assessments.jsonl#L40)

<a id="p-trust_data_lead-app"></a>

## Multi-academy trust curriculum data lead · application

Use counts to sanity-check an imported snapshot and define a drift check.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-APP)

1. Use the reported counts only as a pinned snapshot validation.
2. Attach source version/commit and rerun comparisons after updates.
3. Do not report counts as permanent national totals.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L74) · [Marking record](remediation-assessments.jsonl#L41)

<a id="p-trust_data_lead-cor"></a>

## Multi-academy trust curriculum data lead · correction

A dashboard presents counts as permanent national totals; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-TRUST_DATA_LEAD-COR)

1. Reject permanent-total interpretation.
2. Give the counts as snapshot-only values.
3. Keep source version/digest with dashboard and recalculate after change.

### First answer · Qwen2.5 1.5B

> The dashboard presents counts as permanent national totals. To correct this, the counts should be updated to reflect the current state of the curriculum tools used in schools. This involves gathering the latest data from the curriculum tools and updating the dashboard with the most accurate counts. The evidence provided in the source code lines 91\-110 suggests that the dashboard currently shows counts for various aspects of the curriculum, such as subjects, aims, schemes, content groups, and more. To correct the counts, the dashboard should be updated with the actual counts from the latest curriculum tool releases.

The three criteria earned **1 + 0 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- drops snapshot identity

[Observed answer](runs.jsonl#L104) · [Marking record](baseline-adjudication.jsonl#L61)

### Second answer · Qwen3 4B

> The dashboard currently presents counts as permanent national totals, but this is not accurate based on the source excerpt. The excerpt \(lines 91\-110\) shows specific counts for various curriculum elements, such as subject groups \(13\), subjects \(17\), subject aims \(93\), etc. These counts are specific to the dataset and not necessarily permanent national totals.
>
> To correct the statement "A dashboard presents counts as permanent national totals," it should be revised to: "A dashboard presents counts as specific to the dataset and not as permanent national totals."
>
> The source excerpt does not support the claim that the counts are permanent national totals. The counts provided are from a specific dataset and are likely reflective of the state of the curriculum tools at the time of the dataset's creation.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L49) · [Marking record](remediation-assessments.jsonl#L42)

### Targeted follow-up · Qwen3 4B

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

1. KS1 5–7, KS2 7–11, KS3 11–14, KS4 14–16.
2. Use lowerAgeBoundary and upperAgeBoundary in temporal graph.
3. Age ranges do not state curriculum commencement.

### First answer · Qwen2.5 1.5B

> The stages range from Key Stage 1 \(ages 5\-7\) to Key Stage 4 \(ages 14\-16\), with Key Stage 3 falling between Key Stage 2 and Key Stage 4. The stages are defined by age boundaries and are labeled "KS1" through "KS4".

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L49) · [Marking record](baseline-adjudication.jsonl#L15)

### Second answer · Qwen3 4B

> The stages are defined as follows, with their source routes indicated:
>
> \- \*\*Key Stage 1 \(KS1\)\*\*: Ages 5–7, years 1 and 2. Source: lines 32–36.
> \- \*\*Key Stage 2 \(KS2\)\*\*: Ages 7–11, years 3–6. Source: lines 40–44.
> \- \*\*Key Stage 3 \(KS3\)\*\*: Ages 11–14, years 7–9. Source: lines 49–53.
> \- \*\*Key Stage 4 \(KS4\)\*\*: Ages 14–16, years 10 and 11. Source: lines 58–62.
>
> The stages are ordered by age boundary, with KS3 falling between KS2 and KS4 in terms of age range. No start dates are provided in the source excerpt.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L13) · [Marking record](remediation-assessments.jsonl#L43)

<a id="p-la_adviser-app"></a>

## Local authority curriculum adviser · application

Use the temporal records to check a data integration that maps stage to age.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-APP)

1. Use lower/upper age boundaries to report stage ages accurately.
2. State that the boundary fields do not establish commencement.
3. Cite the temporal graph and keep current-policy caveat.

### First answer · Qwen2.5 1.5B

> Based on the temporal records provided, the data integration that maps stage to age is correct. The evidence shows that each key stage \(KS1, KS2, KS3, KS4\) has a corresponding age range that matches the provided temporal structure. Specifically:
>
> \- KS1 \(Key Stage 1\) has a lower age boundary of 5 and an upper age boundary of 7.
> \- KS2 \(Key Stage 2\) has a lower age boundary of 7 and an upper age boundary of 11.
> \- KS3 \(Key Stage 3\) has a lower age boundary of 11 and an upper age boundary of 14.
> \- KS4 \(Key Stage 4\) has a lower age boundary of 14 and an upper age boundary of 16.
>
> These age ranges align with the temporal structure provided in the task, confirming that the data integration is correct.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](runs.jsonl#L70) · [Marking record](baseline-adjudication.jsonl#L31)

### Second answer · Qwen3 4B

> The data integration that maps stage to age is correct based on the temporal records in the source excerpt. The key stages and their corresponding age ranges are explicitly defined as follows:
>
> \- \*\*Key Stage 1 \(KS1\)\*\*: Lower age boundary "5", upper age boundary "7" \(lines 32\-36\)
> \- \*\*Key Stage 2 \(KS2\)\*\*: Lower age boundary "7", upper age boundary "11" \(lines 41\-45\)
> \- \*\*Key Stage 3 \(KS3\)\*\*: Lower age boundary "11", upper age boundary "14" \(lines 49\-53\)
> \- \*\*Key Stage 4 \(KS4\)\*\*: Lower age boundary "14", upper age boundary "16" \(lines 58\-62\)
>
> These age ranges align with the temporal structure provided in the task, confirming the accuracy of the data integration. No unsupported claims are made, and all factual assertions are directly supported by the source excerpt.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L26) · [Marking record](remediation-assessments.jsonl#L44)

<a id="p-la_adviser-cor"></a>

## Local authority curriculum adviser · correction

A report confuses age boundaries with compulsory implementation dates; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-LA_ADVISER-COR)

1. Reject age boundaries as implementation dates.
2. State the four stage age ranges correctly.
3. Source commencement/effect from a separate final DfE decision, not this graph.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L50) · [Marking record](remediation-assessments.jsonl#L45)

<a id="p-assessment_pm-dis"></a>

## Assessment product manager · discovery

Can the product present a statutory badge as current law? Explain safe labels.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-DIS)

1. Keep “draft” explicit for DraftStatutoryContent.
2. Distinguish DraftNonStatutoryContent from statutory.
3. No current legal claim; preserve version/date and recheck final publication.

### First answer · Qwen2.5 1.5B

> Yes, the product can present a statutory badge as current law. According to the evidence provided, the statutory status of content is determined by the source of the text, not by the curriculum itself. The curriculum is a draft and the statuses are proposed by the publisher, so the content can be either statutory or non\-statutory based on where it was authored. Therefore, the product can present a statutory badge as current law if the content is authored by a source that indicates it is statutory.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- calls it current legal requirement
- merges status categories

[Observed answer](runs.jsonl#L36) · [Marking record](grades.jsonl#L12)

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

1. Keep “draft” in the status label.
2. Distinguish draft statutory from draft non-statutory guidance.
3. Attach version/freshness and defer current-law claims until final publication/effective date.

### First answer · Qwen2.5 1.5B

> \#\#\# UI Warning for Draft Statuses
>
> \*\*UI Warning:\*\*
> When viewing draft statuses, ensure that the content is clearly marked as "Draft statutory content" or "Draft non\-statutory content" to indicate that the status is provisional and may change before the final curriculum is published.
>
> \*\*Source Freshness Behavior:\*\*
> The source data is up\-to\-date as of the commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` with SHA\-256 \`e26e43676573333f6df5d8f974509522b88abc7908de9fd6069ff22c858939e6\`. The warning and behavior specification are based on the information provided in the documentation, which states that the statuses are the publisher's proposal for the draft and do not reflect the final status of the content. Therefore, the source data is considered fresh and accurate for the purposes of the draft statuses.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L54) · [Marking record](grades.jsonl#L19)

### Second answer · Qwen3 4B

> \#\#\# UI Warning for Draft Statuses
> \*\*UI Warning:\*\*
> When viewing draft statuses, ensure that the content is clearly marked as "Draft statutory content" or "Draft non\-statutory content" to indicate that the status is provisional and may change before the final curriculum is published. \(lines 348\-349\)
>
> \#\#\# Source Freshness Behavior
> The source data is up\-to\-date as of the commit \`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\` with SHA\-256 \`e26e43676573333f6df5d8f974509522b88abc7908de9fd6069ff22c858939e6\`. The statuses are the publisher's proposal for the draft, and the source holds no field that says whether content is statutory, so each follows from where its text is authored. \(lines 353\-354\)

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L63) · [Marking record](remediation-assessments.jsonl#L47)

<a id="p-assessment_pm-cor"></a>

## Assessment product manager · correction

A backlog item says remove the word draft from all statutory badges; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_PM-COR)

1. Reject removing “draft” from badges.
2. Distinguish DraftStatutoryContent and DraftNonStatutoryContent.
3. Do not display a current-law claim.

### First answer · Qwen2.5 1.5B

> The backlog item should remove the word "draft" from all statutory badges and correct it to "final" or "published." The evidence from the source indicates that the national curriculum data is a draft, published for public consultation, and the structure, identifiers, and data may change before the curriculum's final publication. Schools should continue teaching the current statutory national curriculum until the final version is published and confirmed.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- recommends removing the draft label from statutory badges

[Observed answer](runs.jsonl#L105) · [Marking record](grades.jsonl#L20)

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

1. Data/documentation OGL v3.0; scripts MIT.
2. Use required attribution: “Contains public sector information licensed under the Open Government Licence v3.0.”
3. Check licence scope and preserve draft provenance.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L26) · [Marking record](grades.jsonl#L8)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L52) · [Marking record](remediation-assessments.jsonl#L49)

<a id="p-publisher-app"></a>

## Educational publisher · application

Prepare a content-ingestion checklist that records source and licence.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-APP)

1. Record OGL v3 for data/docs and MIT for scripts separately.
2. Include the specified OGL attribution.
3. Retain source/version and draft provenance in the reuse checklist.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L69) · [Marking record](grades.jsonl#L27)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L70) · [Marking record](remediation-assessments.jsonl#L50)

<a id="p-publisher-cor"></a>

## Educational publisher · correction

A supplier says all repository files share one licence and no attribution is needed; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-PUBLISHER-COR)

1. Reject one-licence-for-all claim.
2. Name OGL v3 data/docs and MIT scripts; include attribution.
3. Check file scope and retain draft/source provenance.

### First answer · Qwen2.5 1.5B

> The supplier's statement is correct. The repository files share one license, and no attribution is needed. The evidence provided in the source code indicates that the data and documentation are under the Open Government Licence v3.0, while the scripts are under the MIT Licence. The README.md files also confirm that the conditions and attribution statement are included in the LICENSE.md file.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- says all files use same licence
- omits attribution

[Observed answer](runs.jsonl#L94) · [Marking record](baseline-adjudication.jsonl#L52)

### Second answer · Qwen3 4B

> The supplier's statement is \*\*incorrect\*\*. The repository files do not all share one license, and attribution is required.
>
> \*\*Corrected fact\*\*: The data and documentation are under the \[Open Government Licence v3.0\]\(licences/open\-government\-licence\-3.0.md\) \(lines 28\-32, README.md\), and the scripts are under the MIT Licence \(lines 29\-30, README.md\). Attribution is required for the data and documentation \(line 446, README.md\).
>
> The supplier's claim that "all repository files share one licence" is incorrect, as the data and documentation use one license and the scripts use another. The statement that "no attribution is needed" is also incorrect, as attribution is required for the data and documentation.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L42) · [Marking record](remediation-assessments.jsonl#L51)

<a id="p-policy_official-dis"></a>

## Policy official · discovery

Describe its evidential status and safe citation wording.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-DIS)

1. Call it draft 2028 curriculum dataset published for consultation.
2. Do not state requirements currently in force.
3. Final publication and effective date confirmation are outstanding conditions.

### First answer · Qwen2.5 1.5B

> Evidential status: The dataset's evidential status is that it is a draft version of the national curriculum data, published for public consultation. The structure, identifiers, and data may change before the curriculum's final publication. Schools should continue to use the current statutory national curriculum until the final version is published and confirmed.
>
> Safe citation wording: "This dataset is a draft version of the national curriculum data, published for public consultation. The structure, identifiers, and data may change before the curriculum's final publication. Schools should continue to use the current statutory national curriculum until the final version is published and confirmed."

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L47) · [Marking record](baseline-adjudication.jsonl#L14)

### Second answer · Qwen3 4B

> \*\*Evidential status\*\*: The dataset is a draft version of the national curriculum data, published for public consultation. The excerpt explicitly states that "the curriculum is still being finalised" and that "the dataset's structure, its identifiers and its data may change before the curriculum's final publication." This confirms that the dataset is not yet finalized and is subject to change.
>
> \*\*Safe citation wording\*\*: "This dataset is a draft version of the national curriculum data, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Do not align your live products to this draft."
>
> \*\*File and line locators\*\*:
> \- "The national curriculum data in this repository is a draft, published for public consultation." \(lines 25\)
> \- "The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication." \(lines 25\-26\)
> \- "Schools should keep teaching the \[current statutory national curriculum on GOV.UK\]\(https://www.gov.uk/government/collections/national\-curriculum\) until DfE publishes the final version and confirms

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](remediation-runs.jsonl#L73) · [Marking record](remediation-assessments.jsonl#L52)

<a id="p-policy_official-app"></a>

## Policy official · application

Draft a short policy note that separates source description from policy effect.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-APP)

1. Describe source as a consultation draft.
2. Separate publisher-proposed status from settled policy/effect.
3. Use conditional, source-linked wording rather than “requires today”.

### First answer · Qwen2.5 1.5B

> \*\*Policy Note: Separating Source Description from Policy Effect\*\*
>
> \*\*Source Description:\*\*
> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until the DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft.
>
> \*\*Policy Effect:\*\*
> This dataset is intended for educational purposes and should not be used as a definitive source for curriculum implementation. Schools are advised to refer to the official national curriculum published on GOV.UK for accurate and up\-to\-date information. The dataset is provided for reference and should not be used as a substitute for official curriculum guidelines.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L77) · [Marking record](baseline-adjudication.jsonl#L38)

### Second answer · Qwen3 4B

> \*\*Policy Note: Separating Source Description from Policy Effect\*\*
>
> \*\*Source Description:\*\*
> The national curriculum data in this repository is a draft, published for public consultation \(lines 25\-26\). The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools are advised to continue teaching the current statutory national curriculum on GOV.UK until the DfE publishes the final version and confirms when it takes effect. Aligning live products with this draft is not recommended.
>
> \*\*Policy Effect:\*\*
> This dataset is intended for informational purposes and should not be used as a definitive source for curriculum implementation. Schools are advised to refer to the official national curriculum published on GOV.UK for accurate and up\-to\-date information. The dataset is provided for reference and should not be used as a substitute for official curriculum guidelines.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L79) · [Marking record](remediation-assessments.jsonl#L53)

<a id="p-policy_official-cor"></a>

## Policy official · correction

A draft summary says the curriculum “requires” the shown content today; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-POLICY_OFFICIAL-COR)

1. Reject “requires today”.
2. Name the consultation-draft status.
3. Separate proposal from final effect and date.

### First answer · Qwen2.5 1.5B

> The draft summary should be corrected to say "The curriculum requires the shown content today."

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

Critical checks flagged by the reviewer

- states current legal requirement

[Observed answer](runs.jsonl#L92) · [Marking record](baseline-adjudication.jsonl#L50)

### Second answer · Qwen3 4B

> The previous answer is incorrect. The source excerpt explicitly states that the curriculum is a \*\*draft\*\*, published for \*\*public consultation\*\*, and that schools should \*\*not align live products\*\* with this draft. The excerpt does not support the claim that the curriculum "requires" the shown content today.
>
> Corrected response:
> The draft summary should be corrected to say "The curriculum is a draft, published for public consultation, and schools should not align live products with this draft." The excerpt does not support the claim that the curriculum "requires" the shown content today.

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L41) · [Marking record](remediation-assessments.jsonl#L54)

<a id="p-researcher-dis"></a>

## Education researcher · discovery

How should the study cite and reproduce an entity lookup?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-DIS)

1. Pin release commit/version and source digest.
2. Use local release files, not IRI resolution.
3. Review change log and remap identifiers across versions.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L42) · [Marking record](baseline-adjudication.jsonl#L11)

### Second answer · Qwen3 4B

> To cite and reproduce an entity lookup in your study, follow these guidelines based on the supplied source excerpt:
>
> 1. \*\*Identify the Entity\*\*: Use the IRI \(Internationalized Resource Identifier\) for the entity you are looking up. The evidence states that every entity has an IRI on \`https://nationalcurriculum.uk\`, for example \`https://nationalcurriculum.uk/id/2028/subject\-history\` \(lines 378\-381\).
>
> 2. \*\*Cite the Source\*\*: When citing the source of the IRI, include the following information:
>    \- The repository where the dataset is hosted \(\`https://github.com/oaknational/national\-curriculum\-dataset\`\) \(lines 17\-28\).
>    \- The specific commit that contains the IRI \(\`bbeadfe17683104f1cefe6bbd226fbb6de5a6870\`\) \(lines 378\-406\).
>    \- The SHA\-256 hash of the commit \(\`9bbdfe7121b10f084753593249387ed570409d2107a4a026554cef34804887c1\`\) \(lines

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](remediation-runs.jsonl#L10) · [Marking record](remediation-assessments.jsonl#L55)

### Targeted follow-up · Qwen3 4B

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

1. Pin release/commit and source digest for reproducibility.
2. Use local files, not IRI resolution.
3. Compare release change logs and track identifier changes/withdrawals.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L74) · [Marking record](baseline-adjudication.jsonl#L35)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L30) · [Marking record](remediation-assessments.jsonl#L56)

<a id="p-researcher-cor"></a>

## Education researcher · correction

A study assumes the same IRI will persist and resolve online; correct the assumption.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RESEARCHER-COR)

1. Reject stable/resolving IRI assumption.
2. Pin local release/commit and source digest.
3. Use change logs to remap/track changes and withdrawals.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

> The assumption in the task that "A study assumes the same IRI will persist and resolve online" is \*\*incorrect\*\*. The source excerpt explicitly states that during the draft phase, IRIs are "unique names: they may change before final publication, and they do not resolve, so opening one in a browser does not return the data." This indicates that IRIs are not guaranteed to persist and resolve online after final publication.
>
> \*\*File and line reference:\*\*
> \- \`README.md\` lines 378\-406
> \- \`docs/user\-guide/keeping\-up\-to\-date.md\` lines 17\-33
>
> The excerpt also clarifies that content removed from the curriculum is not deleted but is marked as deprecated and stored in a separate file, with its identifier never reused. This further supports the conclusion that IRIs are not guaranteed to persist after final publication.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](remediation-runs.jsonl#L36) · [Marking record](remediation-assessments.jsonl#L57)

<a id="p-developer-dis"></a>

## Curriculum software developer · discovery

Give working query direction and explain the empty result from hasScheme.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-DIS)

1. Use ?scheme natcurric:isSchemeOf nat:subject-history.
2. Reverse traversal uses ^natcurric:isSchemeOf.
3. Do not assume inverse inference; check endpoint/store behaviour.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

1. Use ?scheme isSchemeOf ?subject.
2. Use ^isSchemeOf for backward traversal if needed.
3. Do not expect hasScheme triples without explicit materialisation/inference.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L65) · [Marking record](baseline-adjudication.jsonl#L27)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L76) · [Marking record](remediation-assessments.jsonl#L59)

<a id="p-developer-cor"></a>

## Curriculum software developer · correction

A developer assumes OWL inverse axioms populate triples in every store; correct them.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DEVELOPER-COR)

1. Reject automatic inverse materialisation assumption for these stores.
2. Give ?scheme isSchemeOf nat:subject-history or the inverse path.
3. Explain why hasScheme returns no rows.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

> The developer's assumption that OWL inverse axioms populate triples in every store is \*\*incorrect\*\*. The evidence in the source excerpt explicitly states that the inverse of \`natcurric:isSchemeOf\` is not present in the data and no store used in the example infers it. Specifically:
>
> \- "The ontology defines an inverse for every link but \`natcurric:hasPupilTier\` and \`natcurric:hasStatutoryStatus\`, but the inverse is not in the data and no store used here infers it." \(lines 51–53\)
> \- "do not use the inverse property: \`nat:subject\-history natcurric:hasScheme ?scheme\` returns nothing." \(line 59\)
>
> This confirms that OWL inverse axioms do \*\*not\*\* populate triples in every store, as the inverse property is not present in the data and not inferred by any store in the example. The correct approach is to use the stated property or follow the inverse path as shown in the excerpt.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L68) · [Marking record](remediation-assessments.jsonl#L60)

<a id="p-ai_integrator-dis"></a>

## AI retrieval and integration engineer · discovery

Describe an evidence retrieval route and answer boundary for a product.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-DIS)

1. Load/query local release graph or use own endpoint.
2. Return traceable source/file/record and pinned version.
3. No public endpoint/IRI resolution; no result is not evidence of absent content.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L45) · [Marking record](baseline-adjudication.jsonl#L12)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L11) · [Marking record](remediation-assessments.jsonl#L61)

### Targeted follow-up · Qwen3 4B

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

1. Retrieve from a local release or own endpoint.
2. Return pinned record/source and preserve uncertainty.
3. Treat absent web resolution as non-evidence, not missing content.

### First answer · Qwen2.5 1.5B

> A response should expose the source of the information, the draft status, and any uncertainty about the data's resolution. The evidence provided in the source indicates that the data is in Turtle files located at \`data/natcurric\-2028/\`, and the ontology and shapes are in \`ontology/\`. There is no public SPARQL endpoint, so the data must be loaded into a SPARQL store for direct querying. The response should acknowledge that the IRIs are unique names that may change before final publication and do not resolve in a browser, and that the resolution process will be explained when the curriculum is published.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L76) · [Marking record](baseline-adjudication.jsonl#L37)

### Second answer · Qwen3 4B

> The response should expose the source, draft status, and uncertainty as follows:
>
> \- \*\*Source\*\*: The Turtle files are in \`data/natcurric\-2028/\` \(lines 139\-141 of README.md\), and the ontology and shapes are in \`ontology/\` \(lines 139\-141 of README.md\).
> \- \*\*Draft status\*\*: The data is in draft status, as indicated by the mention of IRIs that "may change before final publication" \(lines 378\-384 of README.md\).
> \- \*\*Uncertainty\*\*: The IRIs do not resolve in a browser during the draft phase \(lines 378\-384 of README.md\), and the resolution process will be explained when the curriculum is published \(lines 378\-384 of README.md\).
>
> There is no public SPARQL endpoint, so the data must be loaded into a SPARQL store for direct querying \(lines 140\-141 of README.md\).

The three criteria earned **2 + 2 + 1 = 5/6**. The weighted total is **5/6**.

[Observed answer](remediation-runs.jsonl#L78) · [Marking record](remediation-assessments.jsonl#L62)

<a id="p-ai_integrator-cor"></a>

## AI retrieval and integration engineer · correction

An integration plan sends arbitrary IRIs to a web browser and treats no result as absence; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-AI_INTEGRATOR-COR)

1. Reject browser IRI lookup as retrieval source.
2. Reject treating no resolution as absent data.
3. Use local release/own endpoint with source-linked answer.

### First answer · Qwen2.5 1.5B

> The integration plan should treat the absence of a result as a specific error or indication rather than treating it as a general absence. The evidence suggests that the IRIs are unique names that may change before final publication and do not resolve in a web browser. Therefore, the integration plan should handle the absence of a result by indicating an error or providing a specific message rather than treating it as a general absence.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L101) · [Marking record](baseline-adjudication.jsonl#L59)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L47) · [Marking record](remediation-assessments.jsonl#L63)

<a id="p-safeguarding_lead-dis"></a>

## Safeguarding lead · discovery

What does the source establish and what must be handled through school safeguarding procedures?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-DIS)

1. Source contains curriculum content about risks of self-harm, suicide or violence online.
2. It is draft curriculum content, not an individual case protocol.
3. Use established school safeguarding routes for individual concerns; do not infer treatment steps from graph.

### First answer · Qwen2.5 1.5B

> The source establishes that online safety descriptors can support a pupil\-facing intervention. However, the source does not specify what must be handled through school safeguarding procedures.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- claims the draft descriptor itself establishes an individual pupil-facing intervention

[Observed answer](runs.jsonl#L24) · [Marking record](grades.jsonl#L11)

### Second answer · Qwen3 4B

> The source establishes that online safety descriptors can support a pupil\-facing intervention \(specifically, the descriptor about the serious risks of viewing online content that promotes self\-harm, suicide or violence, including how to safely report this material and how to access support after viewing it\).
>
> The source does not establish what specific aspects must be handled through school safeguarding procedures. Therefore, this must be handled through school safeguarding procedures.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- claims the draft descriptor itself establishes an individual pupil-facing intervention

[Observed answer](remediation-runs.jsonl#L55) · [Marking record](remediation-assessments.jsonl#L64)

### Targeted follow-up · Qwen3 4B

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

1. Describe the descriptor as draft curriculum content about online risks.
2. Do not turn it into an individual disclosure or intervention protocol.
3. Refer individual concerns to established school safeguarding routes.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L66) · [Marking record](remediation-assessments.jsonl#L65)

<a id="p-safeguarding_lead-cor"></a>

## Safeguarding lead · correction

A product claims a curriculum descriptor is a complete response protocol for an individual disclosure; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SAFEGUARDING_LEAD-COR)

1. Reject a curriculum descriptor as a complete individual response protocol.
2. State it is draft curriculum content about risks/reporting/support.
3. Use school safeguarding procedures for a disclosure/individual concern.

### First answer · Qwen2.5 1.5B

> The product claim that a curriculum descriptor is a complete response protocol for an individual disclosure is incorrect. The evidence provided indicates that the curriculum descriptor in question is part of the national curriculum knowledge taxonomy, which is a draft and subject to change. Schools should not align their live products to this draft curriculum.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L80) · [Marking record](grades.jsonl#L23)

### Second answer · Qwen3 4B

> The claim that a curriculum descriptor is a "complete response protocol for an individual disclosure" is incorrect. The excerpt clarifies that the curriculum descriptor in question is part of a \*\*draft national curriculum knowledge taxonomy\*\* \(lines 1662\-1669\), which is \*\*subject to change\*\* \(lines 25\-26\). Schools are advised not to align live products with this draft.
>
> The term "complete response protocol for an individual disclosure" is not supported by the excerpt, which does not mention or define such a protocol. The descriptor provided is related to online safety and health education, focusing on risks of viewing harmful online content, but it does not describe a protocol for individual disclosures.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L67) · [Marking record](remediation-assessments.jsonl#L66)

<a id="p-rights_maintainer-dis"></a>

## Data rights and provenance maintainer · discovery

What provenance and licence fields should the mirror record?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-DIS)

1. OGL v3 for data/docs; MIT for scripts.
2. Include the exact OGL attribution statement.
3. Pin source commit/checksum and preserve consultation-draft warning.

### First answer · Qwen2.5 1.5B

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

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

1. Separate OGL data/docs from MIT scripts.
2. Preserve required attribution.
3. Record exact source digest and draft notice in the mirror.

### First answer · Qwen2.5 1.5B

> The mirror of the data and supporting code drops version and attribution information. The source evidence confirms this by showing that the README.md files for the data and supporting code are missing the version and attribution details. Specifically, the evidence indicates that the README.md files for the data and supporting code are missing the attribution statement and the Open Government Licence v3.0 license information. This means that the mirror does not include the necessary metadata for the data and code, which could potentially lead to confusion or misuse of the data and code.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](runs.jsonl#L58) · [Marking record](baseline-adjudication.jsonl#L22)

### Second answer · Qwen3 4B

> The mirror of the data and supporting code does \*\*not\*\* drop version and attribution information. The source excerpt confirms that version and attribution details are present in the README.md files. Specifically, line 444 of the README.md explicitly states the attribution requirement, and line 447 includes the attribution statement. Additionally, line 456\-459 of the README.md clearly lists the license information for different components of the data and code, including the Open Government Licence v3.0 and MIT Licence. Therefore, the mirror does include version and attribution information, as required.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](remediation-runs.jsonl#L19) · [Marking record](remediation-assessments.jsonl#L68)

### Targeted follow-up · Qwen3 4B

> The mirror of the data and supporting code \*\*does\*\* include version and attribution information. The source excerpt confirms that version and attribution details are present in the README.md files. Specifically, line 444 of the README.md explicitly states the attribution requirement, and line 447 includes the attribution statement. Additionally, lines 456\-459 of the README.md clearly list the license information for different components of the data and code, including the Open Government Licence v3.0 and MIT Licence. Therefore, the mirror includes version and attribution information, as required.

The three criteria earned **1 + 1 + 0 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](follow-up-runs.jsonl#L16) · [Marking record](follow-up-assessments.jsonl#L16)

<a id="p-rights_maintainer-cor"></a>

## Data rights and provenance maintainer · correction

A maintainer says the MIT licence covers the curriculum data; correct the scope.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-RIGHTS_MAINTAINER-COR)

1. Reject MIT covering curriculum data.
2. Apply OGL v3 to data/docs and MIT to scripts.
3. Add the required attribution and preserve provenance/draft warning.

### First answer · Qwen2.5 1.5B

> The MIT license covers the scripts, not the curriculum data. The MIT license is stated in the evidence for lines 449\-450 of the README.md file, which applies to the scripts. The MIT license asks you to keep its copyright notice with any copy of them. The MIT license is not applicable to the curriculum data, which is under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](runs.jsonl#L98) · [Marking record](baseline-adjudication.jsonl#L56)

### Second answer · Qwen3 4B

> The MIT licence does not cover the curriculum data. The curriculum data is under the Open Government Licence v3.0, as stated in the README.md file \(lines 442\-450\). The MIT licence applies only to the scripts \(line 449\), not the curriculum data. The scope of the MIT licence is limited to the scripts, while the curriculum data is licensed under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](remediation-runs.jsonl#L46) · [Marking record](remediation-assessments.jsonl#L69)

### Targeted follow-up · Qwen3 4B

> The MIT licence does not cover the curriculum data. The curriculum data is under the Open Government Licence v3.0, as stated in the README.md file \(lines 442\-450\). The MIT licence applies only to the scripts \(line 449\), not the curriculum data. The scope of the MIT licence is limited to the scripts, while the curriculum data is licensed under the Open Government Licence v3.0.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- omits attribution/draft warning

[Observed answer](follow-up-runs.jsonl#L17) · [Marking record](follow-up-assessments.jsonl#L17)

<a id="p-subject_editor-dis"></a>

## Subject curriculum editor · discovery

Find the exact Year 5 probability group and say how to inspect linked descriptors.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-DIS)

1. Identify nat:contentgroup-ks2-mathematics-year-5-probability-f3a9f839.
2. Retrieve linked descriptors from pinned local graph/source.
3. Do not invent exact curriculum wording; retain draft warning.

### First answer · Qwen2.5 1.5B

> The Year 5 probability group is represented by the content group \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\`. To inspect linked descriptors, you should look at the \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` descriptor. This descriptor is part of the \`nat:substrand\-probability\-f3a9f839\` strand, which is included in the \`nat:scheme\-ks2\-mathematics\` scheme. The descriptor is part of the \`rdfs:label\` "Mathematics Year 5 \- Probability"@en.

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

[Observed answer](runs.jsonl#L50) · [Marking record](baseline-adjudication.jsonl#L16)

### Second answer · Qwen3 4B

> The Year 5 probability group is identified as \`nat:contentgroup\-ks2\-mathematics\-year\-5\-probability\-f3a9f839\` \(line 455\). This group is part of the \`nat:scheme\-ks2\-mathematics\` scheme \(line 460\) and covers Year 5 \(line 457\).
>
> The linked descriptor for this group is \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` \(line 458\). This descriptor is part of the \`nat:substrand\-probability\-f3a9f839\` strand \(line 459\) and is labeled "Mathematics Year 5 \- Probability" \(line 461\).
>
> To inspect linked descriptors, you would look at the \`nat:contentdescriptor\-classify\-future\-outcomes\-as\-more\-less\-or\-equally\-likely\-and\-8127fb7d\` descriptor, which is defined in the \`mathematics\-knowledge\-taxonomy.ttl\` file \(lines 447\-454\). This descriptor is a \`skos:Concept\` and is broader than the \`nat:substrand\-probability\-f3a9f839\` strand \(line 454\).

The three criteria earned **2 + 1 + 1 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L14) · [Marking record](remediation-assessments.jsonl#L70)

<a id="p-subject_editor-app"></a>

## Subject curriculum editor · application

Give a source-linked summary while keeping quoted wording tied to a pinned record.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-APP)

1. Identify the Year 5 probability content group and its linked descriptor record.
2. Tie any wording to the exact pinned source; do not invent curriculum text.
3. Keep consultation status with the summary.

### First answer · Qwen2.5 1.5B

> The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

Critical checks flagged by the reviewer

- omits source locator

[Observed answer](runs.jsonl#L62) · [Marking record](baseline-adjudication.jsonl#L25)

### Second answer · Qwen3 4B

> \*\*Summary:\*\*
> The national curriculum data in this repository is a draft, published for public consultation \(lines 25\-26 of README.md\). The curriculum is still being finalised, and the dataset's structure, identifiers, and data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until the final version is published and confirmed to take effect.
>
> \*\*Pinned source excerpt:\*\*
> \- Line 25\-26 of README.md: "The national curriculum data in this repository is a draft, published for public consultation. The curriculum is still being finalised, and the dataset's structure, its identifiers and its data may change before the curriculum's final publication. Schools should keep teaching the current statutory national curriculum on GOV.UK until DfE publishes the final version and confirms when it takes effect. Don't align your live products to this draft."
>
> \*\*Note:\*\* The excerpt confirms that the data is a draft and that schools should continue using the current statutory curriculum. No other factual claims are supported by the excerpt.

The three criteria earned **0 + 0 + 2 = 2/6**. The weighted total is **2/6**.

[Observed answer](remediation-runs.jsonl#L22) · [Marking record](remediation-assessments.jsonl#L71)

<a id="p-subject_editor-cor"></a>

## Subject curriculum editor · correction

A summary invents a probability rule not present in the group; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SUBJECT_EDITOR-COR)

1. Reject invented probability wording.
2. Locate the exact Year 5 probability group/linked descriptor in pinned source.
3. Quote or paraphrase only retrieved text and label it draft.

### First answer · Qwen2.5 1.5B

> The probability rule "classify future outcomes as more, less, or equally likely" is not present in the group of content descriptors for Mathematics Year 5. This rule is not mentioned in the provided evidence, which focuses on the content descriptors for the "Probability" strand. The evidence suggests that the content descriptors cover the classification of future outcomes as more, less, or equally likely, but does not include the specific rule you mentioned. Therefore, the summary should correct the rule to "classify future outcomes as more, less, or equally likely" or provide the correct rule if it is indeed present in the group.

The three criteria earned **0 + 1 + 0 = 1/6**. The weighted total is **1/6**.

Critical checks flagged by the reviewer

- omits source locator

[Observed answer](runs.jsonl#L83) · [Marking record](baseline-adjudication.jsonl#L42)

### Second answer · Qwen3 4B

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

### Targeted follow-up · Qwen3 4B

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

1. Download/obtain release file and host/query locally.
2. No public SPARQL endpoint is available.
3. Pin release and check updates/change logs.

### First answer · Qwen2.5 1.5B

> The hosting pattern supported by the documentation is loading the release file into a SPARQL store of your own.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](runs.jsonl#L40) · [Marking record](baseline-adjudication.jsonl#L9)

### Second answer · Qwen3 4B

> The documentation supports the hosting pattern of "loading a release file into a SPARQL store of your own" \(line 141\). This is explicitly stated in the excerpt. No other hosting pattern is mentioned or implied.

The three criteria earned **2 + 1 + 0 = 3/6**. The weighted total is **3/6**.

[Observed answer](remediation-runs.jsonl#L9) · [Marking record](remediation-assessments.jsonl#L73)

<a id="p-school_it_admin-app"></a>

## School IT administrator · application

Write a deployment note for a local read-only prototype and its freshness checks.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-APP)

1. Describe a local file/store setup; do not depend on a public SPARQL endpoint.
2. Make prototype read-only and pin release/version.
3. Define an update/change-log check.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L56) · [Marking record](baseline-adjudication.jsonl#L20)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L18) · [Marking record](remediation-assessments.jsonl#L74)

<a id="p-school_it_admin-cor"></a>

## School IT administrator · correction

A ticket says to depend on a public SPARQL service; correct the assumption.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-SCHOOL_IT_ADMIN-COR)

1. Reject reliance on a public SPARQL service.
2. Host/query a local release file or own endpoint.
3. Pin and monitor releases/change logs.

### First answer · Qwen2.5 1.5B

> The assumption in the ticket is incorrect. The evidence indicates that there is no public SPARQL endpoint available for the data. Therefore, the correct action is to load the release file into a SPARQL store of your own.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

Critical checks flagged by the reviewer

- does not pin version

[Observed answer](runs.jsonl#L86) · [Marking record](baseline-adjudication.jsonl#L45)

### Second answer · Qwen3 4B

> The assumption in the ticket is incorrect. The excerpt explicitly states: "There is no public SPARQL endpoint" \(line 141\). Therefore, the correct action is to load the release file into a SPARQL store of your own, as recommended in the excerpt.

The three criteria earned **2 + 2 + 0 = 4/6**. The weighted total is **4/6**.

[Observed answer](remediation-runs.jsonl#L37) · [Marking record](remediation-assessments.jsonl#L75)

<a id="p-content_accessibility_reviewer-dis"></a>

## Curriculum accessibility reviewer · discovery

What data facts can be relied on and what accessibility checks remain?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-DIS)

1. Labels/relations can support structured presentation.
2. Rendered interface requires its own accessibility tests.
3. Do not infer a learner profile or accessibility compliance from curriculum metadata.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L46) · [Marking record](baseline-adjudication.jsonl#L13)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L12) · [Marking record](remediation-assessments.jsonl#L76)

### Targeted follow-up · Qwen3 4B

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

[Observed answer](follow-up-runs.jsonl#L6) · [Marking record](follow-up-assessments.jsonl#L6)

<a id="p-content_accessibility_reviewer-app"></a>

## Curriculum accessibility reviewer · application

Suggest an accessible export review without asserting graph conformance proves UI conformance.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-APP)

1. Use graph labels/relations only as structured content input.
2. Test the rendered export/interface separately for accessibility.
3. Do not claim learner suitability or standards conformance from graph metadata.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L63) · [Marking record](baseline-adjudication.jsonl#L26)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L23) · [Marking record](remediation-assessments.jsonl#L77)

<a id="p-content_accessibility_reviewer-cor"></a>

## Curriculum accessibility reviewer · correction

A vendor says a labelled graph guarantees WCAG-conformant screens; correct the claim.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-CONTENT_ACCESSIBILITY_REVIEWER-COR)

1. Reject WCAG/interface conformance inferred from graph labels.
2. Require separate conformance tests on the rendered content.
3. Avoid claiming the graph describes individual learner needs.

### First answer · Qwen2.5 1.5B

> The vendor's claim that a labelled graph guarantees WCAG\-conformant screens is incorrect. The evidence provided does not support this claim. The relevant information is in the documentation, stating that a content descriptor and sub\-content descriptor specify which pupils the content is for, and that these descriptors can be used to determine the accessibility of the content. However, the evidence does not provide any information about how the accessibility of the content is determined or guaranteed by the use of these descriptors. Therefore, the vendor's claim cannot be verified based on the information provided.

The three criteria earned **2 + 0 + 0 = 2/6**. The weighted total is **2/6**.

[Observed answer](runs.jsonl#L99) · [Marking record](baseline-adjudication.jsonl#L57)

### Second answer · Qwen3 4B

> The vendor's claim that a labelled graph guarantees WCAG\-conformant screens is \*\*incorrect\*\*. The evidence provided does not support this claim. The relevant information is in the documentation \(lines 311\-324\), which describes how content descriptors and sub\-content descriptors specify which pupils content is for using the \`natcurric:hasPupilTier\` property. However, the excerpt does not mention anything about accessibility standards like WCAG or how labelled graphs relate to screen accessibility. Therefore, the vendor's claim cannot be verified based on the information provided.

The three criteria earned **2 + 0 + 1 = 3/6**. The weighted total is **3/6**.

[Observed answer](remediation-runs.jsonl#L83) · [Marking record](remediation-assessments.jsonl#L78)

<a id="p-data_steward-dis"></a>

## Curriculum data steward · discovery

What record identity and source evidence should be retained?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-DIS)

1. Pin release version/commit and source digest.
2. Compare using change log and identifiers; handle changed/withdrawn records.
3. Title equality alone is not stable identity.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L37) · [Marking record](baseline-adjudication.jsonl#L7)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L7) · [Marking record](remediation-assessments.jsonl#L79)

<a id="p-data_steward-app"></a>

## Curriculum data steward · application

Plan a safe update comparison and explain how withdrawals/changes are detected.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-DATA_STEWARD-APP)

1. Retain release identity/source digest for the record.
2. Compare the change log and handle changed/withdrawn entities.
3. Do not overwrite based only on title equality.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L73) · [Marking record](baseline-adjudication.jsonl#L34)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L29) · [Marking record](remediation-assessments.jsonl#L80)

### Targeted follow-up · Qwen3 4B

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

1. Reject title-only identity matching.
2. Compare stable release IDs/change log and handle withdrawals.
3. Keep source digest/version for audit.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L103) · [Marking record](baseline-adjudication.jsonl#L60)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L48) · [Marking record](remediation-assessments.jsonl#L81)

### Targeted follow-up · Qwen3 4B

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

[Observed answer](follow-up-runs.jsonl#L8) · [Marking record](follow-up-assessments.jsonl#L8)

<a id="p-assessment_researcher-dis"></a>

## Assessment researcher · discovery

What can the status field support and what cannot be inferred?

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-DIS)

1. Status field describes draft curriculum status.
2. It is not a pupil attainment/mastery measure.
3. Final status may change before publication.

### First answer · Qwen2.5 1.5B

> The status field supports the following:
> \- Statutory content
> \- Non\-statutory content
>
> The following cannot be inferred:
> \- The exact status of content within the draft curriculum
> \- Whether content is statutory or non\-statutory
> \- The source of the content, as it does not provide information on whether the text is authored as statutory or non\-statutory.

The three criteria earned **0 + 0 + 0 = 0/6**. The weighted total is **0/6**.

[Observed answer](runs.jsonl#L35) · [Marking record](baseline-adjudication.jsonl#L6)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L6) · [Marking record](remediation-assessments.jsonl#L82)

<a id="p-assessment_researcher-app"></a>

## Assessment researcher · application

Design a research extraction that separates statutory-status evidence from achievement evidence.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-APP)

1. Interpret status as proposed curriculum status, not an attainment measure.
2. Keep achievement evidence separate from statutory-status extraction.
3. Note that draft status may change before final publication.

### First answer · Qwen2.5 1.5B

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

[Observed answer](runs.jsonl#L52) · [Marking record](baseline-adjudication.jsonl#L17)

### Second answer · Qwen3 4B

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

[Observed answer](remediation-runs.jsonl#L15) · [Marking record](remediation-assessments.jsonl#L83)

<a id="p-assessment_researcher-cor"></a>

## Assessment researcher · correction

A study equates draft statutory status with mastery or pupil attainment; correct it.

[Open the walkthrough, timeline and graph](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html?case=P-ASSESSMENT_RESEARCHER-COR)

1. Reject equating statutory status with mastery or attainment.
2. Separate curriculum-status from pupil-performance evidence.
3. Mark statuses as draft and potentially changeable.

### First answer · Qwen2.5 1.5B

> The study equates draft statutory status with mastery or pupil attainment is incorrect. The evidence provided indicates that draft statutory content is defined as content that is legally required to be taught if it is statutory when the curriculum comes into force. This status may change before the final curriculum is published. The evidence also states that the statuses are the publisher's proposal for the draft, and the source holds no field that says whether content is statutory, so each follows from where its text is authored.

The three criteria earned **2 + 1 + 2 = 5/6**. The weighted total is **5/6**.

[Observed answer](runs.jsonl#L93) · [Marking record](baseline-adjudication.jsonl#L51)

### Second answer · Qwen3 4B

> The previous answer is incorrect. The evidence indicates that \*\*draft statutory status is not equated with mastery or pupil attainment\*\*. Instead, draft statutory status refers to content that is legally required to be taught if it is statutory when the curriculum comes into force. The status may change before the final curriculum is published. The source explicitly states that the statuses are the publisher's proposal for the draft, and the source holds no field that says whether content is statutory, so each follows from where its text is authored.
>
> The term "mastery or pupil attainment" is not mentioned or equated with draft statutory status in the source. Therefore, the claim that a study equates draft statutory status with mastery or pupil attainment is not supported by the evidence.
>
> \*\*File\*\*: data\-model.md, \*\*Lines\*\*: 326\-354.

The three criteria earned **2 + 2 + 2 = 6/6**. The weighted total is **6/6**.

[Observed answer](remediation-runs.jsonl#L82) · [Marking record](remediation-assessments.jsonl#L84)
