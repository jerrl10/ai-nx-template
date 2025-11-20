"""Example FastMCP server implementation."""

from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("ai-app-mcp-server")

@mcp.tool()
def example_tool(query: str) -> str:
    """
    Example MCP tool for AI agents.

    Args:
        query: The input query to process

    Returns:
        Processed result
    """
    return f"Processed: {query}"

@mcp.resource("config://settings")
def get_settings() -> dict:
    """Get application settings as an MCP resource."""
    return {
        "app_name": "AI Application",
        "version": "0.1.0"
    }
