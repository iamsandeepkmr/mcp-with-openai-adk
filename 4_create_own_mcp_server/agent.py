from dotenv import load_dotenv
import asyncio
import os
from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio

# Load environment variables
load_dotenv(override=True)

# MCP server config
mcp_server_params = {
    "command": "python",
    "args": ["server.py"]
}

instructions = """
You have access to a simple demonstration MCP server with basic math and text tools.
Use these tools to help with calculations and text manipulation tasks.
Provide clear results from the tool operations.
""".strip()

async def main():
    # Proper lifecycle management
    async with MCPServerStdio(
        params=mcp_server_params,
        client_session_timeout_seconds=60
    ) as server:

        tools = await server.list_tools()
        print(f"Available tools: {[t.name for t in tools]}\n")
        
        agent = Agent(
            name="Simple-Demo-Agent",
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            instructions=instructions,
            mcp_servers=[server]
        )
        
        with trace("traces"):
            result = await Runner.run(agent, "Use the add_numbers tool to add 42 and 8, then reverse the result as text.")
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
