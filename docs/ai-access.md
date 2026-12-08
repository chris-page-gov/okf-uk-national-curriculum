# Read the curriculum with an AI client

Start from the manifest, verify each file and report the upstream revision with every answer. A source IRI identifies a draft record. The pinned GitHub Turtle block is the human-readable citation. The four read-only tools and the equivalent command-line operations use local bytes and require no model API key.

```sh
uv sync --locked
uv run --locked python scripts/curriculum.py search "misleading" --subject Computing --stage "Key Stage 1"
uv run --locked python scripts/curriculum.py links contentgroup-ks1-computing-artificial-intelligence-ai-777f4a09 --predicate includesContentDescriptor
uv run --locked python scripts/curriculum.py read contentdescriptor-understand-that-information-produced-by-ai-technology-may-d0206bb4
uv run --locked python scripts/curriculum.py links contentdescriptor-understand-that-information-produced-by-ai-technology-may-d0206bb4 --predicate hasExample
```

For an MCP-capable client, configure a local stdio server. Replace the two paths with absolute paths in the same checkout. Launching the server does not invoke a model.

```json
{
  "mcpServers": {
    "england-curriculum": {
      "command": "/absolute/path/to/okf-uk-national-curriculum/.venv/bin/python",
      "args": ["/absolute/path/to/okf-uk-national-curriculum/scripts/mcp_server.py"]
    }
  }
}
```

Use `search_curriculum` to find an identifier. Use `read_curriculum` for source text and citations, `curriculum_links` for a page of qualified assertions and `curriculum_trail` for a bounded route. Ask the client to show which direction it followed, the source edition and the draft status. A matching search result is a starting point for inspection.

A browser-only client can fetch `data/search.json`, then the shard identified by the record and its SHA-256 in `data/manifest.json`. Each record has its incoming and outgoing links and source citations. A non-resolving publisher IRI can still be looked up through `data/iri-routes.json`. The complete linked documents and source graphs also work offline. [Worked question](../walkthrough.html) · [Original RDF representations](../data/rdf-sources.json)

The audience graph gives each persona, question, weighted criterion and critical failure its own IRI. Follow a question’s source links for the locked evidence or open its task URL to take it in the browser. The graph includes evaluator information. Use the harness’s prompt-only mode when an answerer should be blind to the marking criteria. [Persona YAML-LD](../examples/personas.yamlld) · [JSON-LD companion](../examples/personas.jsonld)

You can reproduce the worked question directly against the original RDF with `uv run --locked python scripts/query_example.py`. The output retains descriptors even when their optional example is absent. [SPARQL source](../examples/ks1-computing.rq) · [Output](../validation/worked-query.json)

## An observed answer from the live MCP server

A local Qwen2.5 1.5B Instruct client received a compact evidence packet built with seven successful MCP calls. The packet labelled the descriptor **Draft statutory content** and its example **Draft non-statutory content**. The model accurately described the misleading-output proposal and the absence of a specified teaching week. It assigned the example’s status to the statement and omitted the requested A, B and C citations.

An author-side review awarded 4 of 10 marks. It gave two marks for describing the proposed content and two for handling the teaching week. The statement status, example distinction and source citations each received zero. The status reversal is a critical failure. This single worked trial illustrates why a source-grounded answer still needs its own check. The separate role trials have their own cases and denominators. [Exact tool calls, source evidence and unedited response](../validation/mcp-answer.json) · [Role trial results](../evaluation/results-summary.md)

To replay, point `CURRICULUM_LLAMA_CLI` and `CURRICULUM_GGUF_PATH` to the local CPU build and model documented in the trial results. Run `uv run --locked python scripts/mcp_answer_trial.py`. The script starts the read-only MCP server and passes the resulting source packet to the local client.

## Use the worked answers

Call `list_curriculum_questions` to find a question and `read_curriculum_walkthrough` with its case ID to retrieve the authored answer, story, task timeline, exact source revision, upstream documents, graph focus and line-level citations. The response labels editorial interpretation separately from publisher evidence. A client can display the authored answer verbatim. Each role question also returns the reader link for its marked AI trials. Keep the tool out of blind model evaluations.

```sh
uv run --locked python scripts/curriculum.py questions --persona governor
uv run --locked python scripts/curriculum.py walkthrough P-PUPIL_KS1-COR
```

The second local client replayed the original computing question using seven stdio MCP calls. The revised evidence packet labels the content group, selected statement and publisher example separately. Qwen3-4B identified the statement as draft statutory, the example as draft non-statutory and the absence of a teaching week in the supplied evidence. It cited A, B and C. Both the client and prompt changed, so this observation cannot isolate their individual effects. [Prompt, source records and unedited answer](../validation/mcp-answer-retest.json)

## Return a checked answer for a known question

The example local client gives Qwen3 the question and the catalogue entries for the constituent. The model chooses an identifier. The client checks the selected entry against the constituent and full question. If the model supplies an incorrect identifier, the client can recover the one entry with exactly that question and constituent. It opens the verified identifier over stdio MCP and displays the source-linked editorial answer verbatim. It withholds a response when it cannot establish the match. This route serves the published question set. An open-ended question still requires its own evidence search.

Across all 90 known questions, Qwen3 chose 89 identifiers correctly. The client recovered one misspelt identifier for the data steward’s correction question by matching the full question and constituent. All 90 displayed answers matched the authored text and pinned citations.

Run `uv run --locked python scripts/grounded_client.py` to verify the saved observations offline. To repeat the model selection, serve the same Qwen3 GGUF with llama.cpp on loopback, using CPU inference and reasoning off. Pass `--model-file /path/to/Qwen3-4B-Q4_K_M.gguf --port 18149 --output /path/to/new-observation.json`. The client checks the running server’s model file and its SHA-256. [Observed selections, returned text and citations](../validation/grounded-client.json)


## Ask a connected client about the AI comparison

> Use the read-only curriculum tools to compare the key stage 1 statement on misleading AI output with the 2026 OECD expectation. Start with `curriculum_ai_comparison` and the `mapping` view for `eng-oecd-ks1-output`. Give the original direction, both source locators and the reason for the classification. Use the `statement` view to distinguish the example from the descriptor. Explain what a pupil is expected to understand and what would require independent demonstration. Mark any teaching suggestion as an editorial proposal.

All routine comparisons can use the downloaded evidence. The source register identifies where checking original wording requires a publisher or mirror. [Worked query and views](ai-comparison/walkthrough.md)
