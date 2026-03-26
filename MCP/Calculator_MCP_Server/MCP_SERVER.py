import socket
import asyncio
from fastmcp import FastMCP,Client
import os
from langchain_core.tools import tool
PORT = 8000

def test_port(port=PORT):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.bind(('127.0.0.1', port))
            return False
        except socket.error:
            return True

f"Port {PORT} is available: {not test_port()}"

def print_stream_info(read, write, _sid, verbose=False):
    """Print information about the read/write streams and session ID.
    """
    if verbose:
        print("READ (receives FROM server):")
        print(read)
        print()
        
        print("WRITE (sends TO server):")
        print(write)
        print()
        
        print("SESSION ID:")
        print(_sid())

@tool
def multiply(a:int,b:int):
    """Multiply two numbers."""
    return a*b

# print(multiply.name)
# print(multiply.description)
# print(multiply.args)

# print("What is 2 x 3?")
# print("Answer: " + str(multiply.invoke({"a": 2, "b": 3})))

mcp = FastMCP(
    name='CalculatorMCPServer',
    instructions="""
    This server provides data analysis tools.
    Call get_average() to analyze numerical data.
    """
)

@mcp.tool
def add(a: int, b: int) -> int:
    """
    Add two integers together.

    Args:
        a (int): The first integer.
        b (int): The second integer.

    Returns:
        int: The sum of `a` and `b`.

    Example:
        >>> add(3, 5)
        8
    """
    return a + b


@mcp.tool
def subtract(a: int, b: int) -> int:
    """
    Subtract one integer from another.

    Args:
        a (int): The number to subtract from.
        b (int): The number to subtract.

    Returns:
        int: The result of `a - b`.

    Example:
        >>> subtract(10, 4)
        6
    """
    return a - b

@mcp.resource('file:///endpoint/{name}')
def return_template_document(name: str)-> str:
    '''Read a document by name'''
    return f'Document contents of {name}'

@mcp.resource("file://endpoint2/{name}")
def read_document(name: str) -> str:
    """Read a document by name from the path directory"""
    try:
        # Read from the actual file system path
        with open(f"path/{name}", "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"Document '{name}' not found in path directory"
    except Exception as e:
        return f"Error reading document: {str(e)}"

@mcp.prompt(title='Code Review')
def review_code(code: str)-> str:
    return f"Please review this code:\n\n{code}"
client = Client(mcp)
    
async def call_add_tools(a:int, b:int):
    async with client:
        result = await client.call_tool('add',{
            'a': a,
            'b': b
        })
        return result

async def call_substract_tools(a:int, b:int)->int:
    async with client:
        result = await client.call_tool('subtract',{
            'a':a,
            'b':b
        })
        return result

async def call_resource(name):
    async with client:
        result = await client.read_resource(f"file:///endpoint/{name}")
        return result

async def call_resource2(name):
    async with client:
        result = await client.read_resource(f"file://endpoint2/{name}")
        return result

async def call_prompt(code):
    async with client:
        response = await client.get_prompt('review_code',{
            'code':code
        })
        return response
            
async def main():
    # # response = await call_resource2('README.txt')
    # # resource = response[0]
    # # print(f"uri:      {resource.uri}")
    # # print(f"mimeType: {resource.mimeType}")
    # # print(f"meta:     {resource.meta}")
    # # print(f"text:     {resource.text}")
    # response = await call_prompt("CODE TO BE REVIEWED")
    # message=response.messages[0]
    # print(f"Prompt Role:{message.role}")
    # print(f"Prompt Content:{message.content.text}")    
    print(f"Starting MCP HTTP server on port {PORT}")

    await mcp.run_http_async(port=PORT)
    
asyncio.run(main())

