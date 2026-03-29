from dotenv import load_dotenv
import asyncio
import os
from agents import Agent, Runner, trace
from agents.mcp import MCPServerStdio

# Load environment variables
load_dotenv(override=True)

# MCP server config
playwright_params = {"command": "npx","args": [ "@playwright/mcp@latest"]}
# playwright_params = {"command": "npx","args": [ "@playwright/mcp@latest", "--headless"]}

instructions = """
You browse the internet to accomplish your instructions.
You are highly capable at browsing the internet independently to accomplish your task, 
including accepting all cookies and clicking 'not now' as
appropriate to get to the content you need. If one website isn't fruitful, try another. 
Be persistent until you have solved your assignment,
trying different options and sites as needed.
""".strip()

async def main():
    # Proper lifecycle management
    async with MCPServerStdio(
        params=playwright_params,
        client_session_timeout_seconds=60
    ) as server:

        playwright_tools = await server.list_tools()
        # print("Available tools:", playwright_tools)
        agent = Agent(
            name="MCP-Agent",
            model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
            instructions=instructions,
            mcp_servers=[server]
        )
        with trace("traces"):
            # Use Playwright only when a real browser is needed—like filling forms, clicking through pages, handling logins/popups, or revealing dynamic content. For simple queries or static data, skip it and use direct LLM instead.
            result = await Runner.run(agent, "Go to https://github.com/search and search for 'python machine learning'. Click on the first result repository, then extract its README content and tell me what the project does in 2-3 sentences.")
            print(result.final_output)

if __name__ == "__main__":
    asyncio.run(main())
