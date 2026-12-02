import os
import sys
from dataclasses import dataclass

from agents import Agent, Runner, RunContextWrapper, function_tool
from agents.mcp import MCPServerStdio

from app.security import User, authorize


@dataclass
class AgentContext:
    user: User


async def fetch_document(user: User) -> str:

    authorize(user, user.tenant_id)

    async with MCPServerStdio(
        name="Document Server",
        params={
            "command": sys.executable,
            "args": [
                "-m",
                "app.mcp_server",
                user.tenant_id,
            ],
        },
    ) as server:

        result = await server.call_tool("read_document", {})

        if result.isError:
            raise RuntimeError("Document tool failed")

        return "\n".join(
            item.text
            for item in result.content
            if item.type == "text"
        )


@function_tool
async def read_document(
    ctx: RunContextWrapper[AgentContext],
) -> str:
    """Read the authenticated user's document."""

    return await fetch_document(ctx.context.user)


async def run_agent(user: User) -> str:

    agent = Agent[AgentContext](
        name="Document Assistant",
        instructions="Use read_document and summarize its result.",
        model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
        tools=[read_document],
    )

    result = await Runner.run(
        agent,
        "Read and summarize my document.",
        context=AgentContext(user=user),
        max_turns=4,
    )

    return result.final_output
