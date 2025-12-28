# LaZyMCP

LaZyMCP is a collection of personal Model Context Protocol (MCP) servers implemented as single Python scripts. These servers are designed for personal use, such as local chat applications using tools like LM Studio or other MCP-compatible clients.

## Features

- Standalone Python scripts that can be run independently
- Easy integration with MCP-compatible clients
- Lightweight and efficient implementations
- Designed for local development and personal use

## Available MCP Servers

### Search Server

The `search.py` script implements a search functionality that can be integrated with your MCP client.

## Usage

### With MCP Clients

Add to your MCP settings (e.g., in LM Studio or other MCP-compatible applications):

```json
{
  "mcpServers": {
    "search": {
      "command": "uv",
      "args": [
        "run",
        "/path/to/lazymcp/search.py"
      ]
    }
  }
}
```

### Running Scripts Directly

Each script can be run independently:

```bash
uv run python search.py
```

## Configuration

Each script may have its own configuration options. Check the individual script files for details on available environment variables or command-line arguments.
