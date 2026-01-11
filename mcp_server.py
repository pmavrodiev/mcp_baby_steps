from datetime import datetime
from fastmcp import FastMCP
from starlette.requests import Request
from starlette.responses import PlainTextResponse


mcp = FastMCP(name="Math & Time Server",
              host="127.0.0.1",
              port=3333,
              sse_path= "/mcp",
              message_path = "/messages/",
              stateless_http=False,
              log_level="DEBUG",
              instructions="""
                This server is very simple.
                """,
              version = "0.0.0"
)

@mcp.custom_route("/health", methods=["GET"])
async def health_check(request: Request) -> PlainTextResponse:
    return PlainTextResponse("OK")


@mcp.tool(tags='public')
def greet(name: str) -> str:
    """Prints a hello message"""
    return f"Hello, {name}!"

@mcp.tool()
def add_numbers(a: float, b: float) -> float:
    """Add two numbers"""
    return a + b


@mcp.tool()
def current_time() -> str:
    """Get the current time"""
    return datetime.now().isoformat()

@mcp.resource("data://config")

def get_config() -> dict:
    """Provides the application configuration."""
    return {"theme": "dark", "version": "0.0.0"}


if __name__ == "__main__":    
    mcp.run(transport='http')
