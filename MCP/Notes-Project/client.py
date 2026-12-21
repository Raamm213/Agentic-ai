import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from rich import print

server_params = StdioServerParameters(
    command = "uv",
    args=[
        "run",
        "python",
        "-m",
        "notes_project.server"
          ],
)

async def main():
    async with stdio_client(server=server_params) as (read,write):
        async with ClientSession(read, write) as session:
            
            await session.initialize()

            result = await session.initialize()

            print("Connected to MCP server")
            print(result.server_info)
            print(result.capabilities)
            
            
            tools =await session.list_tools()
            
            for tool in tools.tools:
                print(tool.name)
                print(tool.description)
                print(tool.input_schema)
                
            result = await session.call_tool(
                "add_note",
                arguments={
                    "note" : "this is the first note which is added using the manually created MCP client"
                }
            )
            
            result2 = await session.call_tool(
                "summa",
                arguments = {
                    "note" : "this is an error check note string, so dont take it seriouly"
                }
            )
            
            print("result ===> ",result)
            print("###"*8)
            print("result2 ===> ",result2)
            
if __name__ == "__main__":
    asyncio.run(main())