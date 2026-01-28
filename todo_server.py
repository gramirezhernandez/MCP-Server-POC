# todo_server.py
import asyncio
from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

# In-memory storage
todos = []

# Create server instance (name and version only)
app = Server("todo-server")

@app.list_tools()
async def list_tools() -> list[Tool]:
    """Define available tools"""
    return [
        Tool(
            name="add_todo",
            description="Add a new todo item to the list. Use this when the user wants to create or remember a task.",
            inputSchema={
                "type": "object",
                "properties": {
                    "task": {
                        "type": "string",
                        "description": "The task description to add to the todo list"
                    }
                },
                "required": ["task"]
            }
        ),
        Tool(
            name="list_todos",
            description="List all todo items with their completion status. Shows a numbered list with checkmarks for completed items.",
            inputSchema={
                "type": "object",
                "properties": {}
            }
        ),
        Tool(
            name="complete_todo",
            description="Mark a specific todo item as complete by its number in the list. Use this when a task is finished.",
            inputSchema={
                "type": "object",
                "properties": {
                    "index": {
                        "type": "number",
                        "description": "The 1-based index of the todo item to mark as complete (e.g., 1 for the first item)"
                    }
                },
                "required": ["index"]
            }
        )
    ]

@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    """Handle tool calls"""
    
    if name == "add_todo":
        task = arguments["task"]
        todos.append({"task": task, "done": False})
        return [TextContent(
            type="text",
            text=f"✓ Added todo: {task}"
        )]
    
    elif name == "list_todos":
        if not todos:
            return [TextContent(type="text", text="📝 No todos yet! Add one to get started.")]
        
        result = ["📝 Your TODO List:"]
        for i, todo in enumerate(todos, 1):
            status = "✓" if todo["done"] else "○"
            result.append(f"{i}. [{status}] {todo['task']}")
        
        return [TextContent(
            type="text",
            text="\n".join(result)
        )]
    
    elif name == "complete_todo":
        index = int(arguments["index"]) - 1
        
        if index < 0 or index >= len(todos):
            return [TextContent(
                type="text",
                text=f"❌ Invalid index. Please choose a number between 1 and {len(todos)}"
            )]
        
        todos[index]["done"] = True
        return [TextContent(
            type="text",
            text=f"✓ Completed: {todos[index]['task']}"
        )]
    
    else:
        return [TextContent(
            type="text",
            text=f"Unknown tool: {name}"
        )]

async def main():
    """Run the server"""
    async with stdio_server() as (read_stream, write_stream):
        await app.run(
            read_stream,
            write_stream,
            app.create_initialization_options()
        )

if __name__ == "__main__":
    asyncio.run(main())