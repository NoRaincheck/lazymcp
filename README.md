# LaZyMCP

LaZyMCP is a collection of personal Model Context Protocol (MCP) servers implemented as single Python scripts. These servers are designed for personal use, such as local chat applications using tools like LM Studio or other MCP-compatible clients.

## Features

- Standalone Python scripts that can be run independently
- Easy integration with MCP-compatible clients
- Lightweight and efficient implementations
- Designed for local development and personal use

## Prerequisites

- Python 3.8 or higher
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/lazymcp.git
   cd lazymcp
   ```

2. Install dependencies using uv:
   ```bash
   uv sync
   ```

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

## Development

To run the scripts in development mode:

```bash
# Install in development mode
uv sync --dev

# Run a specific server
uv run python search.py
```

## Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

Please ensure your code follows the project's style guidelines and includes appropriate tests where applicable.
