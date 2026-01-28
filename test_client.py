# test_client.py
import asyncio
import json
import sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_todo_server():
    """Test the TODO server"""
    
    # Connect to the server
    server_params = StdioServerParameters(
        command="python3",
        args=["todo_server.py"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize
            await session.initialize()
            
            # List available tools
            tools = await session.list_tools()
            print("Available tools:")
            for tool in tools.tools:
                print(f"  - {tool.name}: {tool.description}")
            print()
            
            # Add a todo
            print("Adding todo: Buy groceries")
            result = await session.call_tool("add_todo", {"task": "Buy groceries"})
            print(f"Result: {result.content[0].text}\n")
            
            # Add another todo
            print("Adding todo: Walk the dog")
            result = await session.call_tool("add_todo", {"task": "Walk the dog"})
            print(f"Result: {result.content[0].text}\n")
            
            # List todos
            print("Listing all todos:")
            result = await session.list_tools()
            result = await session.call_tool("list_todos", {})
            print(f"{result.content[0].text}\n")
            
            # Complete a todo
            print("Completing todo #1")
            result = await session.call_tool("complete_todo", {"index": 1})
            print(f"Result: {result.content[0].text}\n")
            
            # List todos again
            print("Listing all todos after completion:")
            result = await session.call_tool("list_todos", {})
            print(f"{result.content[0].text}\n")

if __name__ == "__main__":
    asyncio.run(test_todo_server())