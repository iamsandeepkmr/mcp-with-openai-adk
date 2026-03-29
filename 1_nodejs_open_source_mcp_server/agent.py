from dotenv import load_dotenv
import asyncio
import os
from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio

# Load environment variables
load_dotenv(override=True)

# MCP server config
mcp_server_params = {
    "command": "npx",
    "args": ["-y", "@modelcontextprotocol/server-filesystem", "."]
}

async def main():
    # Proper lifecycle management
    async with MCPServerStdio(
        params=mcp_server_params,
        client_session_timeout_seconds=60
    ) as mcp_server:

        file_tools = await mcp_server.list_tools()
        # print("Available tools:", file_tools)
        agent = Agent(
            name="MCP-Agent",
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=(
                "You are a helpful file system assistant."
                "When listing files, format the output as a numbered list."
                "Do not delete any files."
            ),
            mcp_servers=[mcp_server]
        )
        with trace("investigate"):
            result = await Runner.run(agent, "List the files in the current directory and write the result to output.txt")
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
