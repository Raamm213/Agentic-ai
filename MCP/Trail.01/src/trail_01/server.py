from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Trail 01 Server")

@mcp.tool()
def health_check() -> bool:
    """_summary_

    Returns:
        bool: _description_
    """
    
    return True

@mcp.tool()
def add_note(note: str) -> str:
    """_summary_

    Args:
        note (str): _description_

    Returns:
        str: _description_
    """
    return f"Note added: {note}"


@mcp.tool()
def summa_tool(required : bool) -> bool:
    """Takes a boolean and gives off a boolean"""
    return required

if __name__ == "__main__":
    mcp.run(transport="stdio")