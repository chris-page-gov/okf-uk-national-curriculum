# Curriculum atlas

Explore the Department for Education’s **draft national curriculum for England**, proposed for first teaching in 2028. Find a curriculum statement, follow its placement in a programme of study, see how an example is classified and open the exact lines in the publisher’s source. Producer release 0.2.0 adds walkthroughs and evaluation to curriculum source edition 0.1.0. The UK repository name identifies the project. The source covers England and is under consultation. [Open the atlas](https://chris-page-gov.github.io/okf-uk-national-curriculum/) · [DfE consultation](https://www.gov.uk/government/consultations/education-for-all-a-national-curriculum-with-ambition-for-every-child) · [Current statutory curriculum](https://www.gov.uk/government/collections/national-curriculum)

**Choose a walkthrough.** There are 90 source-linked questions. Each opens a worked answer, task timeline and editable graph. Select a relationship or combine filters for subject, stage, year, record type, draft status and pupil tier. [Question walkthroughs](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthroughs.html) · [Text edition](docs/questions.md)

**Try a question.** What does the draft say about misleading AI output in key stage 1? Follow the computing scheme to its four proposed statements. Compare one statement’s draft statutory status with the example’s own status. Try the independently authored classroom activity and mark a response against three observable criteria. [Worked question, captioned video and activity](https://chris-page-gov.github.io/okf-uk-national-curriculum/walkthrough.html) · [Open the full graph in OKF Explorer](https://chris-page-gov.github.io/okf-explorer/explore/?bundle=https%3A%2F%2Fchris-page-gov.github.io%2Fokf-uk-national-curriculum%2Fokf-explorer.json)

The local Qwen client answered all 84 constituent tasks. In 21 selected answers, an author-side reviewer awarded 56 of 126 points and flagged nine answers. The evaluation includes a separate example where the model retrieved the right source statements and then confused their status. [Trial results](evaluation/results-summary.md) · [Exact MCP evidence and answer](validation/mcp-answer.json)

## What you can do

| If you want to… | Start here |
| --- | --- |
| Find a proposal for a subject, key stage or year | [Search the atlas](https://chris-page-gov.github.io/okf-uk-national-curriculum/). Six filters cover subject, stage, year, type, status and pupil tier. Unspecified values remain visible. |
| Read offline or follow identifiers with an AI client | [Command-line and MCP guide](docs/ai-access.md), [machine entry point](llms.txt), [Markdown index](bundle/index.md) |
| Test a tool or observe a human completing a task | [Try a task in the browser](https://chris-page-gov.github.io/okf-uk-national-curriculum/evaluation.html) · [Personas, questions, additive marks, replay and observations](docs/evaluation.md) |
| Design a learning resource or compare international approaches | [Evidence on standards, platforms, tools and pedagogy](research/international.md), [teaching and assessment targets](source/editorial/learning.yamlld) |
| Inspect the edition or reproduce it | [Verification](docs/verification.md), [source register](source/README.md), [domain profile](domain-profile/profile.yaml), [known limits and handover](REPOSITORY_STATUS.md) |

## Coverage and provenance

The source edition contains 17 subjects, 57 schemes and 2,055 content descriptors. This producer publishes 7,932 typed named records and qualifies all 38,918 source relationships between them. Each assertion retains the predicate, direction, authority, derivation, evidence and rights. The 37 original Turtle files include catalogue metadata, language-tagged values, blank nodes and validation shapes. Their union contains 65,888 distinct RDF triples. Source-faithful YAML-LD and JSON-LD preserve each complete file. The separately navigable graph organises named records and assertions into 256 shard pairs. Four vocabulary properties occur as predicates and have no named-to-named incident edge. [Coverage](data/coverage.json) · [File-level RDF distributions](data/rdf-sources.json) · [Example YAML-LD](examples/ai-at-key-stage-1.yamlld) · [Checksums](data/manifest.json)

This is an independent adaptation of Oak National Academy’s machine-readable publication, pinned at edition 0.1.0. Contains public sector information licensed under the Open Government Licence v3.0. [Pinned source](https://github.com/chris-page-gov/national-curriculum-dataset/tree/bbeadfe17683104f1cefe6bbd226fbb6de5a6870) · [Rights, attribution and software terms](LICENSE_DECISIONS.md) · [How to contribute](CONTRIBUTING.md)

## Format and discovery

The Markdown bundle declares OKF core 0.3. The producer also implements the Explorer bundle-wiki v2 semantic profile. The large-corpus descriptor loads the whole edition. A second descriptor opens the 15-record worked example. [Pinned core specification](https://github.com/open-knowledge-format/open-knowledge-format/blob/527e81aff55992be21507e97004286789126f88c/SPEC.md) · [Repository semantic contract](okf.semantic.json) · [Standards register](https://github.com/chris-page-gov/okf-explorer/blob/main/docs/okf-standards.md) · [Machine register](https://raw.githubusercontent.com/chris-page-gov/okf-explorer/main/registry/okf-standards.json) · [Central bundle directory](https://github.com/chris-page-gov/okf-explorer/blob/main/docs/public-bundle-access.md)
