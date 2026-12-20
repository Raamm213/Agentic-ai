from mcp.server.mcpserver import MCPServer
mcp = MCPServer("Smart Notes Server")


@mcp.tool()
def health_check() -> bool:
    """Check whether the server is running."""
    return True


@mcp.tool()
def add_note(note: str) -> str:
    """Add a new note."""
    return f"Note added: {note}"


if __name__ == "__main__":
    mcp.run(transport="stdio")