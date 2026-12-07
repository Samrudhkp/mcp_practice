# Company info MCP server

A small Python MCP server that Claude Desktop can launch over stdio. It exposes two tools backed by fictional sample data for a made-up company, Northwind Paper Co.

- `get_company_policy` returns a fictional policy (`pto`, `remote-work`, or `expenses`).
- `get_employee_info` returns a fictional confidential employee record (`E-1001`, `E-1002`, or `E-1003`).

There is no chatbot and no MCP client in this repo. Claude Desktop is the client.

## What the code does

`server.py` uses `MCPServer` from the official `mcp` Python SDK. In mcp 1.x that class was called `FastMCP` and lived at `mcp.server.fastmcp`. In mcp 2.x it was renamed to `MCPServer`. The way you register tools did not change.

```python
from mcp.server import MCPServer

mcp = MCPServer("company-info")

@mcp.tool()
def get_company_policy(topic: str) -> str:
    """Retrieve a fictional Northwind Paper Co. policy by topic."""
    ...
```

- The constructor name (`company-info`) is the server name Claude Desktop shows.
- `@mcp.tool()` registers the function. The docstring becomes the tool description the model reads. The type hints become the argument schema.
- `mcp.run(transport="stdio")` blocks and speaks MCP on stdin and stdout. That is the transport Claude Desktop uses for a local server. Do not `print()` from the server: stdout is the protocol stream. The SDK sends normal logs to stderr.

## Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows, activate with `.venv\Scripts\activate`.

## Connect Claude Desktop

Claude Desktop starts the server itself. You only tell it which Python and which file.

1. Install the dependencies in a virtualenv, as above.
2. Open the Claude Desktop config file:
   - macOS: `~/Library/Application Support/Claude/claude_desktop_config.json`
   - Windows: `%APPDATA%\Claude\claude_desktop_config.json`
3. Add the `company-info` entry. Use absolute paths. Replace the placeholders with the real path to this project. A copy of the shape is in `claude_desktop_config.example.json`.

macOS or Linux:

```json
{
  "mcpServers": {
    "company-info": {
      "command": "/ABSOLUTE/PATH/TO/mcp_practice/.venv/bin/python",
      "args": ["/ABSOLUTE/PATH/TO/mcp_practice/server.py"]
    }
  }
}
```

Windows:

```json
{
  "mcpServers": {
    "company-info": {
      "command": "C:\\ABSOLUTE\\PATH\\TO\\mcp_practice\\.venv\\Scripts\\python.exe",
      "args": ["C:\\ABSOLUTE\\PATH\\TO\\mcp_practice\\server.py"]
    }
  }
}
```

If the file already has other servers, add `company-info` inside the existing `mcpServers` object instead of replacing the file.

4. Quit Claude Desktop completely and open it again. The server does not reload while the app is running.
5. In a chat, ask for a policy or an employee. For example: "What is the PTO policy?" or "Look up employee E-1002." Claude will call the matching tool.

Running `python server.py` in a terminal looks idle. That is expected: the process is waiting for a client to write MCP messages to stdin.
