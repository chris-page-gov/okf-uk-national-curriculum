# Does the draft require pupils to create with AI?

A computing teacher wants to know whether pupils must independently use AI in primary school and which later activities could show that they can create, verify and revise their own work. A reviewer wants to know how the proposed answer changes when an optional example, an international expectation or an editorial proposal enters the graph.

1. Open Computing progression and expand the key stage 1 material. Follow the descriptor about misleading information and its linked example. Their pinned source lines are 818 and 1432. The descriptor is draft statutory content and the example is draft non-statutory content. Read the primary guidance for key stages 1 and 2 and compare the four groups of 4, 6, 7 and 2 descriptors. [Computing progression](../../ai-comparison.html?view=progression)
2. Open the crosswalk from key stage 1. Inspect each side’s locator. Choose the target endpoint to see every mapping involving the same OECD competency. The arrow still points from the England descriptor to the OECD expectation. In Explorer, open Graph on the mapping record. Read the two relationships and their evidence. [Worked mapping](../../ai-comparison.html?view=mappings&endpoint=oecd-final-engage-3) · [Explorer graph record](https://chris-page-gov.github.io/okf-explorer/explore/?bundle=https%3A%2F%2Fchris-page-gov.github.io%2Fokf-uk-national-curriculum%2Fdata%2Fai-comparison-explorer.json#records/eng-oecd-ks1-output.md)
3. Filter the ledger to records marked as inferred opportunities with the intent to create. Compare the pupil performance a teacher might elicit with what the cited statement actually requires. Contrast this with the optional computing prototype. Use the subject and stage coverage view to find the inventory and the size of the reviewed sample. [Inferred creative opportunities](../../ai-comparison.html?view=ledger&interpretation=inferred-opportunity&intent=create) · [Subject and stage denominators](../../ai-comparison.html?view=partitions)
4. Compare the final OECD Create domain with UNESCO’s design dimension. Open a competency to see the selected objective, activity, assessment or mastery expectations, its edition and source licence. Look up the separate May 2025 edition and compare counts. [Edition records](../../ai-comparison.html?view=frameworks) · [Mapped and unmapped competencies](../../ai-comparison.html?view=coverage)
5. Follow the publication timeline to the consultation and proposed first teaching. Read Chris Page’s proposed key stage 3 task. Follow its evidence to the learning study, then open the recommendation to assess independent transfer. The recommendation is an editorial proposal. Its connection to evidence does not give it statutory status. [Timeline](../../ai-comparison.html?view=timeline) · [Proposals](../../ai-comparison.html?view=proposals) · [Readiness scenarios](../../ai-comparison.html?view=scenarios)

## Repeat the enquiry through MCP

Call the read-only tool `curriculum_ai_comparison` with the fields below. The overview lists the available views. Read successive pages using the returned `next_offset`; the result gives the total and the number omitted from each page.

| View | Identifier | Evidence returned |
| --- | --- | --- |
| `progression` | `Key Stage 1` | Statement IDs, wording and source status. Pass a statement ID to `statement` for its linked examples and guidance. |
| `mapping` | `eng-oecd-ks1-output` or `oecd-final-engage-3` | Original direction, classification, two evidence locators, rationale and reviewer status. |
| `subject-review` | `inferred-opportunity` | Source record and independently proposed use. Use the stage or subject to narrow the sample. |
| `competencies` | `oecd-review` or `oecd-final` | Each edition’s individual competency records. |
| `recommendations` | `assess-independent-transfer` | IDs of supporting study and proposals. Follow each in its matching view. |
| `source_register` | `bastani-high-school` | Publication, version, locator, retrieved representation and checksum. |
| `contributors` | `julia-adamson` | Confirmed appointment and source. Unresolved statement authorship is recorded in the evidence review. |

The same records are available in the local JSON export for offline work. For example, `jq '.mapping_coverage["oecd-final"]' data/ai-comparison.json` reproduces the final edition denominator. [Downloadable evidence](../../data/ai-comparison.json)

## Verify the graph itself

The YAML-LD and JSON-LD files contain the same named RDF graph, identified by `https://chris-page-gov.github.io/okf-uk-national-curriculum/data/ai-comparison.yamlld#comparison`. Its 582 entities and 1,030 qualified relationships use the same routes as the compact Reader descriptor. A native curriculum relationship retains its original evidence and authority. The comparison’s normalised relationships link independently authored records and carry a checksum of the comparison data. The mapping record itself holds the alignment, direction, rationale and two source locators.

In the key stage 1 example, Graph shows the England descriptor, the OECD competency, the mapping and the independent imagination proposal. The proposal points to the mapping as evidence. The graph does not assign that proposal to DfE. [Open YAML-LD in Explorer](https://chris-page-gov.github.io/okf-explorer/explore/?bundle=https%3A%2F%2Fchris-page-gov.github.io%2Fokf-uk-national-curriculum%2Fdata%2Fai-comparison.yamlld#records/eng-oecd-ks1-output.md)
