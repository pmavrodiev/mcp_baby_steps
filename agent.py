import asyncio
from mcp_client import MCPClient
from dotenv import load_dotenv
import os

load_dotenv()
github_pat = os.environ["GITHUB_PAT"]


config = {
    "mcpServers": {
        "simple": {            
            "transport": "http", 
            "url": "http://127.0.0.1:3333/mcp",
        },
        "github": {
            "transport": "http",
            "url": "https://api.githubcopilot.com/mcp/",
            "headers": {
                "Authorization": f"Bearer {github_pat}"
            }
        }
    }
}

async def main():

    client = MCPClient(config)

    async with client:
        await client.ping()

        tools = await client.list_tools()
        print("Tools:")
        for tool in tools:
            print(f"Tool Name: {tool.name}")
            print(f"Tool Title: {tool.title}")
            print(f"Tool Desc: {tool.description}")

            # print(tool)

        print("\nadd_numbers:", await client.call_tool("simple_add_numbers",
            {"a": 1, "b": 2}
        ))

        print("\ncurrent_time:", await client.call_tool("simple_current_time",
            {}
        ))

if __name__ == "__main__":
    asyncio.run(main())
    

