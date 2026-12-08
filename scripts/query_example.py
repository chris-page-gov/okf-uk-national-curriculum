"""Replay the worked curriculum question directly against the original RDF."""

import json

from corpus import ROOT, SOURCE
from rdflib import Graph

graph = Graph()
for path in sorted((SOURCE / "data/natcurric-2028/subjects/computing").glob("*.ttl")):
    graph.parse(path, format="turtle")
query = (ROOT / "examples/ks1-computing.rq").read_text()
results = graph.query(query)
rows = [
    {str(key): str(value) for key, value in item.asdict().items()} for item in results
]
assert len({r["descriptor"] for r in rows}) == 4
selected = next(r for r in rows if r.get("example", "").endswith("/example-e464b43d"))
assert selected["descriptorStatus"].endswith("/DraftStatutoryContent")
assert selected["exampleStatus"].endswith("/DraftNonStatutoryContent")
print(json.dumps(rows, indent=2))
