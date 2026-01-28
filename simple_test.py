# simple_test.py
import asyncio
import sys
import os

# Make sure we can import from current directory
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

async def test_basic():
    """Test the server functions directly"""
    from todo_server import todos, call_tool, list_tools
    
    print("=== Testing TODO Server ===\n")
    
    # Test list_tools
    print("1. Getting available tools:")
    tools = await list_tools()
    for tool in tools:
        print(f"   - {tool.name}: {tool.description}")
    print()
    
    # Test add_todo
    print("2. Adding todo: 'Buy groceries'")
    result = await call_tool("add_todo", {"task": "Buy groceries"})
    print(f"   {result[0].text}")
    print()
    
    # Test add another todo
    print("3. Adding todo: 'Walk the dog'")
    result = await call_tool("add_todo", {"task": "Walk the dog"})
    print(f"   {result[0].text}")
    print()
    
    # Test list_todos
    print("4. Listing all todos:")
    result = await call_tool("list_todos", {})
    print(f"   {result[0].text}")
    print()
    
    # Test complete_todo
    print("5. Completing todo #1:")
    result = await call_tool("complete_todo", {"index": 1})
    print(f"   {result[0].text}")
    print()
    
    # Test list again
    print("6. Listing todos after completion:")
    result = await call_tool("list_todos", {})
    print(f"   {result[0].text}")
    print()
    
    # Test invalid index
    print("7. Testing error handling (invalid index):")
    result = await call_tool("complete_todo", {"index": 99})
    print(f"   {result[0].text}")
    print()
    
    print("=== All tests completed! ===")

if __name__ == "__main__":
    asyncio.run(test_basic())