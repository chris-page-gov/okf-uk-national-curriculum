# Maintain the curriculum producer

Use Python 3.12 and uv 0.13.4. The default check uses the locked Python and browser packages and installed Chrome. It checks the semantic contract, publication contract and domain profile against local copies of the pinned Explorer schemas. It needs no account, model or API key. Run it from the repository root.

```sh
uv sync --locked
npm ci --ignore-scripts --no-audit --no-fund
make check
```

Edit authored inputs in `source/` or `evaluation/`. The case IDs join upstream evidence, questions, worked answers, grades and public walkthrough URLs. Keep those identifiers stable. To add a case, supply its rubric, worked answer and graph focus. The builder rejects a missing case, unknown record or unsupported relationship. Historical answer receipts stay bound to the source revision that was put to the model. [Evaluation](evaluation.md)

Build the generated projections with `make build EXPLORER_ROOT=/path/to/pinned/okf-explorer`. The Explorer revision and its dependency setup are in the verification guide. Open a feature branch and pull request. Update the changelog and relevant guides, inspect the diff and require the curriculum validation workflow to pass. The default branch requires an up-to-date pull request and the passing GitHub Actions job named `verify`. One maintainer can merge with zero reviewer approvals. [Branch rules](https://github.com/chris-page-gov/okf-uk-national-curriculum/rules/28987115) · [Reproduction guide](verification.md)

The normal check also rebuilds the Gemma prompt and evidence hashes and verifies all 84 marks, paired comparisons and published recommendations without loading a model. The hosted comparison also checks 336 responses, prompt and answer hashes, three reviews per response and 28 historical calibration answers. A fresh inference run writes separate observations. [Replay the hosted comparison](../evaluation/hosted/protocol.md) · [Replay the Gemma trial](../evaluation/gemma-personas.md#reproduce-the-trial) · [Reproduce the matched first-answer comparison](../evaluation/blind-model-comparison.md#reproduce-the-trial)

Serve the producer with `python3 -m http.server 8765 --bind 127.0.0.1` and open `http://127.0.0.1:8765/walkthroughs.html`. Run the 90-case Chrome test with `node scripts/walkthrough_browser.cjs http://127.0.0.1:8765/`. The producer’s locked npm dependencies supply the browser library.

GitHub Pages serves the committed default branch. After merging, wait for the deployment to report success and run `make verify-live REVISION=FULL_MERGE_SHA`. This compares served bytes against the exact Git commit and exercises both the producer and the public Explorer. It follows the two learning catalogue entries into the Reader, checks the curriculum descriptor hash and finds the supplementary graph through the Reader selector. The worked mapping links the source statement at line 818 to the OECD competency and the independent proposal. Add `EVIDENCE_DIR=/path/to/release-evidence` to save the JSON receipts and graph screenshots as release assets. [Verification details](verification.md)
