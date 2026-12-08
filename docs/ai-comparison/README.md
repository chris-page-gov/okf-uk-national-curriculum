# AI curriculum evidence

The starting revision was curriculum producer release 0.2.0 at `78e4a3232f874573c3849394876e37133e21e286`. The locked `make check` passed before changes, including the 90 walkthroughs. The curriculum is the unchanged England consultation snapshot `bbeadfe17683104f1cefe6bbd226fbb6de5a6870`. The comparison is independent editorial material and uses local identifiers for the frameworks and the original publisher IRIs for curriculum endpoints.

- [Trace a curriculum question through the graph and MCP](walkthrough.md)
- [Source register and checksums](source-register.md)
- [Framework editions, educational initiatives and reuse conditions](framework-detail.md)
- [Evidence review and research register](evidence-review.md)
- [Curriculum evaluation and reproduction](curriculum-evaluation.md)
- [Alternative curriculum proposal](alternative-curriculum.md)
- [Draft formal consultation response](consultation-response.md)
- [Recorded AI client answers and marks](../../evaluation/ai-comparison/README.md)
- [Outstanding scope](outstanding.md)

Run `make check` to regenerate the comparison in memory, validate the JSON and YAML-LD projections, and check curriculum and MCP regression cases. Run `uv run --locked python scripts/ai_comparison.py` after editing the independently authored inputs. The existing graph and source identifiers are unchanged. Find the comparison alongside the atlas. It is also identified as a separate distribution in the OKF bundle descriptor. [Comparison interface](../../ai-comparison.html) · [Machine export](../../data/ai-comparison.json) · [YAML-LD](../../data/ai-comparison.yamlld)
