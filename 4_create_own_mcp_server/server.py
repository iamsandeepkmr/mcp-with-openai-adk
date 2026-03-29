"""
Simple MCP Server Example
Demonstrates how to create a basic MCP server with FastMCP
"""

from mcp.server.fastmcp import FastMCP
from datetime import datetime

mcp = FastMCP("simple-demo-server")

@mcp.tool()
def add_numbers(a: float, b: float) -> str:
    """Add two numbers together"""
    return f"{a} + {b} = {a + b}"


@mcp.tool()
def reverse_text(text: str) -> str:
    """Reverse a given text string"""
    return f"Original: {text}\nReversed: {text[::-1]}"


@mcp.tool()
def get_current_time() -> str:
    """Get the current date and time"""
    return f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"


if __name__ == "__main__":
    mcp.run(transport='stdio')
