from fastmcp import Client

class MCPClient(Client):
   
    async def list_tools(self):
        return await super().list_tools()

    async def call_tool(self, name: str, arguments: dict):
        return await super().call_tool(name, arguments)
