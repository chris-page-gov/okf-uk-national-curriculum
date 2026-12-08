# Verify the curriculum edition

The source register pins the input revision and individual file digests. Verification starts from those bytes. A record count, an RDF graph comparison, a browser journey and a learner observation each answer a different question.

| Question | Evidence |
| --- | --- |
| Does the entire Markdown tree satisfy core 0.3 and import into the deterministic Explorer projection? | [Core checker](../validation/core.json) and [guarded validator](../validation/guard.json) |
| Was the original RDF preserved? | Each file has an isomorphic JSON-LD expansion, including blank nodes. The YAML-LD companion decodes to the same object. [File-level audit](../validation/source-rdf.json) · [Publisher SHACL report](../validation/upstream-shacl.nt) |
| Can each directed relationship be traced? | The checker independently enumerates typed nodes and edges from the pinned RDF, checks each source and evidence hash, compares direct triples and reified statements, and verifies the runtime and every incident-route commitment. [Graph check](../validation/graph.json) · [Reconciler](../validation/reconciler.json) |
| Do the facet counts describe the actual records? | [Facet report](../validation/facets.json) · [Classification plane](../domain-profile/facet-plane.json) |
| Can a person or AI client reach the source? | [Real-browser journeys](../validation/browser.json) · [MCP transport journey](../validation/mcp.json) · [Evaluation and observed answers](evaluation.md) |
| Can another build reproduce the edition? | [Independent double-build comparison](../validation/rebuild.json) · [Verified Pages revision and public browser journeys](../validation/post-deploy-deep-links.json) · [Deployment history](https://github.com/chris-page-gov/okf-uk-national-curriculum/deployments/github-pages) |

## Rebuild locally

Use Python 3.12 and the locked environment. In the following commands, the producer and Explorer are sibling checkouts. Use a clean separate Explorer checkout if your working copy has changes. The source inventory is already included.

```sh
git clone https://github.com/chris-page-gov/okf-explorer.git ../okf-explorer
git -C ../okf-explorer checkout --detach 0e608e350ae6a437ead2977749c9a5b148f8ebe2
uv sync --locked
uv run --locked python scripts/build.py
uv run --locked python scripts/build_explorer.py --explorer ../okf-explorer
uv run --locked python scripts/editorial.py
uv run --locked python scripts/evaluation_graph.py
uv run --locked python scripts/walkthroughs.py
uv run --locked python scripts/case_comparisons.py
uv run --locked python scripts/ai_comparison.py
uv run --locked python scripts/check.py
uv run --locked python scripts/check_mcp.py
uv run --locked python scripts/check_evaluation.py
uv run --locked python scripts/release_checks.py
uv run --locked python scripts/release_checks.py --compare /path/to/independent/rebuild
```

For an independent rebuild, repeat the two build commands with `--out /path/to/independent/rebuild`. Use the same `--out` option for the editorial, evaluation graph, walkthrough, case comparison and AI evidence builders. The comparison reads every generated file in the second directory and checks the two edition manifests. A changed source edition requires a new inventory and reviewed change to the corpus contract.

The producer also runs Explorer’s `scripts/check_okf_03_source.py bundle --require-0.3`, `scripts/reconcile_okf_repositories.py --repo . --strict` and the domain profile and facet checkers from the pinned authoring kit. Run these with the dependencies and uv version in the Explorer lock. Its reconciler samples documents and relationships. The producer’s graph verifier checks the complete named graph. The semantic output contract uses the plain YAML-LD paths for cross-tool readability. Compressed copies are bound by the edition manifest.

## Browser and publication

Install the producer’s locked browser libraries with `npm ci --ignore-scripts`. Use installed Chrome. Run `node scripts/browser_check.cjs` against the public atlas and Explorer, or supply the producer and Explorer base URLs and an optional receipt filename. The checks inspect the full descriptor, follow an individual relationship to its source, open the compact fixture, exercise the weighted human observation export and collect browser errors.

Promote the exact committed files to the public default branch. GitHub Pages serves its root, with Jekyll disabled. Compare the Pages build revision with GitHub’s default-branch revision and compare the served descriptor and manifest SHA-256 values with the same Git objects. Exercise the public overview and record routes in a fresh browser. Run `uv run --locked python scripts/check_public.py FULL_GIT_REVISION` to verify the public branch, successful Pages deployment and served files including semantic shards. Keep observations with the release so a future change in the shared Explorer remains detectable.

The producer does not collect learner data. Human observations, client answers and deterministic checks have distinct evidence records. [Research and evaluation](evaluation.md) · [Source rights](../LICENSE_DECISIONS.md)

The complete Explorer descriptor reports zero publisher resource records. The independent activity and its teaching and assessment links are distributed separately from the official curriculum graph. The persona graph has its own counts and evidence. [Teaching resource](../examples/learning.jsonld) · [Persona graph check](../validation/evaluation-graph.json)

Every reader-generated format, topic and tag has an entry in the endpoint label index. The producer checks these labels across every record shard. The real graph journey opens the selected computing descriptor, waits for its neighbourhood to draw and checks that each endpoint has a label.

The versioned GitHub release attaches the final unauthenticated browser and byte-verification receipts to the exact tagged main commit. This allows a receipt to identify the revision it tested without having to include its own digest in that revision. [Release 0.2.0 and public receipts](https://github.com/chris-page-gov/okf-uk-national-curriculum/releases/tag/v0.2.0) · [First-edition receipts](https://github.com/chris-page-gov/okf-uk-national-curriculum/releases/tag/v0.1.0)

The owner discovery check inspected public Markdown indexes after adoption. It found this repository’s declared 0.3 index and both descriptors. The public calculation covered 223 repositories, recovered four truncated trees and left no public index pending. [Public discovery receipt](../validation/public-discovery.json)
