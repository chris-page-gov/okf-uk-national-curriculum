"""Assemble a source packet over live MCP, then submit a question to a local GGUF client."""

import asyncio
import hashlib
import json
import subprocess
import sys

from corpus import COMMIT, ROOT
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def packet():
    server = StdioServerParameters(
        command=sys.executable, args=[str(ROOT / "scripts/mcp_server.py")]
    )
    trace = []
    evidence = []
    async with stdio_client(server) as pipes, ClientSession(*pipes) as session:
        await session.initialize()

        async def call(name, **args):
            response = await session.call_tool(name, args)
            assert not response.isError
            value = json.loads(response.content[0].text)
            trace.append(
                {
                    "tool": name,
                    "arguments": args,
                    "response_sha256": hashlib.sha256(
                        response.content[0].text.encode()
                    ).hexdigest(),
                }
            )
            return value

        query = await call(
            "search_curriculum",
            query="artificial intelligence",
            subject="Computing",
            stage="Key Stage 1",
            kind="ContentGroup",
        )
        group = next(
            r for r in query["records"] if "artificial-intelligence" in r["id"]
        )
        contents = await call(
            "curriculum_links",
            identifier=group["id"],
            predicate="includesContentDescriptor",
        )
        evidence.append(
            {
                "citation": "A",
                "group": group["title"],
                "stage": group["facets"]["stage"],
                "subject": group["facets"]["subject"],
                "descriptors": [r["title"] for r in contents["links"]],
                "source": contents["links"][0]["assertion"]["evidence"][0]["url"],
            }
        )
        target = next(
            r for r in contents["links"] if "incorrect or misleading" in r["title"]
        )
        for citation, node in [("B", target["record"]), ("C", None)]:
            if node is None:
                examples = await call(
                    "curriculum_links",
                    identifier=target["record"],
                    predicate="hasExample",
                )
                node = examples["links"][0]["record"]
            item = await call("read_curriculum", identifier=node)
            status = await call(
                "curriculum_links", identifier=node, predicate="hasStatutoryStatus"
            )
            evidence.append(
                {
                    "citation": citation,
                    "title": item["title"],
                    "edition": item["edition"],
                    "status": status["links"][0]["title"],
                    "source": status["links"][0]["assertion"]["evidence"][0]["url"],
                }
            )
    return trace, evidence


if __name__ == "__main__":
    trace, evidence = asyncio.run(packet())
    question = "What does the England draft propose about misleading AI output in key stage 1 computing? Explain the status of the statement and its example. Does it specify a teaching week? Cite the evidence using A, B or C."
    prompt = (
        "Answer using only the evidence below. Keep the proposed edition distinct from current requirements.\n"
        + question
        + "\n"
        + json.dumps(evidence, ensure_ascii=False)
    )
    command = [sys.executable, str(ROOT / "evaluation/llama_cli_client.py")]
    result = subprocess.run(
        command, input=prompt, text=True, capture_output=True, timeout=180, check=True
    )
    answer = result.stdout.strip()
    if not answer:
        raise ValueError("Client returned an empty response")
    print(
        json.dumps(
            {
                "kind": "live MCP evidence followed by local model answer",
                "source_revision": COMMIT,
                "client": "Qwen2.5 1.5B Instruct, Q4_K_M, local llama.cpp CPU-only",
                "question": question,
                "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
                "mcp_trace": trace,
                "evidence_packet": evidence,
                "answer": answer,
            },
            indent=2,
            ensure_ascii=False,
        )
    )
