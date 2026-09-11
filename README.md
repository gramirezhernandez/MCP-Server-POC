# TODO MCP Server (stdio)

Minimal [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) server that exposes a small in-memory TODO list over **stdio**.

## What it does

- Runs an MCP server named `todo-server` (`todo_server.py`)
- Stores todos in memory (they reset when the process restarts)
- Exposes 3 tools: add, list, complete

## Requirements

- Python 3.10+ (recommended)
- `mcp` Python package

Install dependency:

```bash
pip install mcp
```

## Run the server

The server speaks MCP over stdin/stdout (it is meant to be launched by an MCP client).

```bash
# Windows
py todo_server.py

# macOS/Linux
python3 todo_server.py
```

## Tools

### `add_todo`

Add a new todo item.

**Input**

```json
{ "task": "string" }
```

### `list_todos`

List all todo items with completion status (1-based indices).

**Input**

```json
{}
```

### `complete_todo`

Mark a todo item complete by its 1-based index.

**Input**

```json
{ "index": 1 }
```

## Test / example clients

### Direct function test (no MCP transport)

```bash
py simple_test.py
```

### MCP stdio client test

```bash
py test_client.py
```

> Note: `test_client.py` currently uses `command="python3"` in `StdioServerParameters`. On Windows, change that to `py` (or `python`) if needed.

## Example MCP client configuration

Most MCP clients allow you to register a stdio server by command + args. Example shape:

```json
{
  "mcpServers": {
    "todo-server": {
      "command": "py",
      "args": ["C:\\\\path\\\\to\\\\todo_server.py"]
    }
  }
}
```

> Important: Use an **absolute path** for `todo_server.py`. That way the server can be launched (and show as **connected**) even when your client is running from a different project or folder.

## Using it with Factory.ai (Droid)

Factory can run this as a **stdio MCP server** and expose its tools inside Droid sessions.

### Option A: add it from the CLI (recommended)

1) Install and sign in to the Droid CLI (see Factory docs).

2) Add the server:

```bash
# Windows
droid mcp add todo-server "py C:\path\to\todo_server.py" --type stdio

# macOS/Linux
droid mcp add todo-server "python3 /path/to/todo_server.py" --type stdio
```

3) In a Droid session, type `/mcp` to confirm it shows as **connected**, then call the tools.

Depending on the UI, the tools may appear namespaced (for example `todo_server___add_todo`) to avoid collisions.

### Option B: commit a project config (`.factory/mcp.json`)

Create `.factory/mcp.json` in the repo root:

```json
{
  "mcpServers": {
    "todo-server": {
      "type": "stdio",
      "command": "py",
      "args": ["C:\\\\path\\\\to\\\\todo_server.py"],
      "disabled": false
    }
  }
}
```

Notes:

- Project configs are meant to be committed and shared. Do not put secrets in them.
- Use an **absolute path** in `args`. Relative paths often break when the session starts from another working directory.
- If you want this server available from **other projects/folders**, add the same entry to your **user** config:
  - macOS/Linux: `~/.factory/mcp.json`
  - Windows: `%USERPROFILE%\.factory\mcp.json`
