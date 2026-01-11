
import asyncio
from mcp_client import MCPClient

async def main():

    async with MCPClient("http://127.0.0.1:3333/mcp") as client:

        await client.ping()

        tools = await client.list_tools()
        print("Tools:")
        for tool in tools:
            print(tool)

        print("\nadd_numbers:", await client.call_tool(
            "add_numbers",
            {"a": 1, "b": 2}
        ))

        print("\ncurrent_time:", await client.call_tool(
            "current_time",
            {}
        ))

if __name__ == "__main__":
    asyncio.run(main())
    

