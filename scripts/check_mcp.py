"""Run a curriculum evidence journey over the MCP stdio transport."""

import asyncio
import json
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def check():
    server = Path(__file__).with_name("mcp_server.py")
    params = StdioServerParameters(command=sys.executable, args=[str(server)])
    async with stdio_client(params) as channels, ClientSession(*channels) as client:
        await client.initialize()
        names = sorted(t.name for t in (await client.list_tools()).tools)

        async def call(tool, **kwargs):
            result = await client.call_tool(tool, kwargs)
            assert not result.isError, result.content
            return json.loads(result.content[0].text)

        search = await call(
            "search_curriculum",
            query="incorrect or misleading",
            subject="Computing",
            stage="Key Stage 1",
        )
        descriptor = "contentdescriptor-understand-that-information-produced-by-ai-technology-may-d0206bb4"
        assert any(r["id"] == descriptor for r in search["records"])
        links = await call(
            "curriculum_links", identifier=descriptor, predicate="hasExample"
        )
        example = links["links"][0]["record"]
        assert example == "example-e464b43d"
        value = await call("read_curriculum", identifier=example)
        trail = await call(
            "curriculum_trail", start=example, target=descriptor, max_steps=1
        )
        assert trail["path"][0]["direction"] == "in"
        assert value["source"][0]["x-sha256"] and "#L" in value["source"][0]["resource"]
        questions = await call("list_curriculum_questions")
        assert len({case["id"] for case in questions["cases"]}) == 90
        authored = json.loads(
            (server.parents[1] / "source/editorial/worked-answers.json").read_bytes()
        )
        checked = set()
        for case in questions["cases"]:
            guide = await call("read_curriculum_walkthrough", case_id=case["id"])
            assert guide["case_id"] == case["id"]
            assert guide["worked_answer"] == authored[case["id"]]
            assert guide["question"] == case["question"]
            assert guide["story"] and guide["graph_reading"]
            assert len(guide["task_milestones"]) == 2 and all(
                milestone["when"] and milestone["action"]
                for milestone in guide["task_milestones"]
            )
            if case["id"].startswith("P-"):
                assert guide["paired_client_evaluation"].endswith(
                    "#" + case["id"].lower()
                )
            else:
                assert guide["paired_client_evaluation"] is None
            assert guide["source_revision"] == search["source_revision"]
            assert guide["sources"] and all(
                search["source_revision"] in u for u in guide["sources"]
            )
            assert guide["graph_citations"] and all(
                "#L" in s["resource"] for s in guide["graph_citations"]
            )
            checked.add(case["id"])
        assert checked == set(authored)
        worked = await call("read_curriculum_walkthrough", case_id="P-PUPIL_KS1-COR")
        assert worked["source_revision"] == search["source_revision"]
        assert (
            "5 to 7" in worked["worked_answer"]
            and worked["graph_record"] == "key-stage-1"
        )
        assert all(search["source_revision"] in url for url in worked["sources"])
        assert (
            await client.call_tool(
                "read_curriculum_walkthrough", {"case_id": "missing"}
            )
        ).isError
        comparison = await call("curriculum_ai_comparison")
        assert comparison["framework_counts"]["oecd-final"]["count"] == 19
        by_subject = await call(
            "curriculum_ai_comparison", view="audit", identifier="Music", limit=2
        )
        assert len(by_subject["records"]) == 2 and by_subject["omitted"] > 0
        mapping = await call(
            "curriculum_ai_comparison", view="mapping", identifier="example-c92a6d12"
        )
        assert mapping["records"][0]["target"] == "oecd-final-engage-3"
        assert len(mapping["records"][0]["sources"]) == 2
        return {
            "walkthroughs": len(questions["cases"]),
            "exact_editorial_answers_with_pinned_sources": len(checked),
            "worked_answer_checked": worked["case_id"],
            "status": "passed",
            "transport": "stdio",
            "tools": names,
            "source_revision": search["source_revision"],
            "descriptor": descriptor,
            "example": example,
            "assertion": links["links"][0]["assertion"]["@id"],
            "source_citation": value["source"][0]["resource"],
            "reverse_traversal": trail["path"][0]["direction"],
        }


if __name__ == "__main__":
    print(json.dumps(asyncio.run(check()), indent=2))
