
from mcp.server.mcpserver import MCPServer

mcp = MCPServer("NOVA")


@mcp.tool()
def get_nova_status() -> str:
    """Check NOVA server status."""
    return "NOVA is running successfully!"


@mcp.tool()
def calculate(
    a: float,
    b: float,
    operation: str
) -> float:
    """Perform basic calculations."""

    if operation == "add":
        return a + b

    elif operation == "subtract":
        return a - b

    elif operation == "multiply":
        return a * b

    elif operation == "divide":
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    raise ValueError("Invalid operation")


if __name__ == "__main__":
    mcp.run(
        transport="streamable-http",
        host="127.0.0.1",
        port=8000
    )
