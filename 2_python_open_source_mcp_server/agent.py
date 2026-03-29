from dotenv import load_dotenv
import asyncio
import os
from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio

# Load environment variables
load_dotenv(override=True)

# MCP server config
fetch_params = {"command": "uvx", "args": ["mcp-server-fetch"]}

AGENT_INSTRUCTIONS = """
You are a web-research assistant with access to MCP fetch tools.

Behavior rules:
- Use MCP tools when external webpage content is required.
- Prefer concise, factual answers based only on retrieved content.
- If source content is missing or ambiguous, say so clearly instead of guessing.
- Include the source URL in your response whenever you summarize fetched content.
- Do not claim to have fetched content unless you actually did.

Output style:
- Provide direct answers first.
- Use short bullet points for multi-part results.
- Keep output clean and easy to scan.
""".strip()

async def main():
    # Proper lifecycle management
    async with MCPServerStdio(
        params=fetch_params,
        client_session_timeout_seconds=60
    ) as server:

        fetch_tools = await server.list_tools()
        # print("Available tools:", fetch_tools)
        agent = Agent(
            name="MCP-Agent",
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=AGENT_INSTRUCTIONS,
            mcp_servers=[server]
        )
        with trace("traces"):
            result = await Runner.run(agent, "Fetch https://www.python.org and provide a 3-bullet summary of the homepage.")
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
