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
