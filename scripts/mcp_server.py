"""Read-only stdio MCP interface to the local, digest-checked curriculum edition."""

from ai_comparison import query
from curriculum import Reader
from mcp.server.fastmcp import FastMCP

app = FastMCP("England curriculum · 2028 consultation draft")
reader = Reader()


@app.tool()
def search_curriculum(
    query: str = "", subject: str = "", stage: str = "", kind: str = "", limit: int = 12
) -> dict:
    """Find records in the consultation draft. Filters use source labels such as Computing and Key Stage 1."""
    return reader.search(query, subject, stage, kind, limit)


@app.tool()
def read_curriculum(identifier: str) -> dict:
    """Read exact source values and citations. Navigate larger neighbourhoods with curriculum_links."""
    doc = reader.read(identifier)
    return {
        **{k: v for k, v in doc.items() if k not in ("in", "out")},
        "incoming": len(doc["in"]),
        "outgoing": len(doc["out"]),
        "edition": "England consultation draft 0.1.0, proposed for 2028",
        "revision": reader.manifest["source_revision"],
    }


@app.tool()
def curriculum_links(
    identifier: str,
    direction: str = "out",
    predicate: str = "",
    offset: int = 0,
    limit: int = 8,
) -> dict:
    """Follow actual directed statements with their authority, source digest and evidence."""
    return reader.evidence(identifier, direction, predicate, offset, limit)


@app.tool()
def curriculum_trail(start: str, target: str, max_steps: int = 4) -> dict:
    """Explain a bounded path between two records. Incoming traversal retains the source direction."""
    return reader.trail(start, target, max_steps)


@app.tool()
def list_curriculum_questions(persona: str = "", kind: str = "") -> dict:
    """Find walkthrough IDs by constituent or task type."""
    return reader.list_walkthroughs(persona, kind)


@app.tool()
def read_curriculum_walkthrough(case_id: str) -> dict:
    """Return an authored worked answer, separated from cited curriculum evidence. Use outside blind trials."""
    return reader.walkthrough(case_id)


@app.tool()
def curriculum_ai_comparison(
    view: str = "overview", identifier: str = "", offset: int = 0, limit: int = 12
) -> dict:
    """Discover AI evidence with overview. Follow the listed views using their IDs. Mapping accepts either endpoint and retains direction. Use next_offset until it is null."""
    return query(view, identifier, offset, limit)


if __name__ == "__main__":
    app.run(transport="stdio")
