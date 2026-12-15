from mcp.server.fastmcp import FastMCP

mcp = FastMCP("My Server")

@mcp.tool()
def add(a: int, b: int):
    return a + b

app = mcp.streamable_http_app()