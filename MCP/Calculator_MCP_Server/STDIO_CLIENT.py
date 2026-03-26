from fastmcp import Client
from fastmcp.client.transports import StdioTransport
import asyncio

transport_stdio = StdioTransport(
    command='python',
    args = ['STDIO_SERVER.PY']
)

client = Client(transport_stdio)

async def test_client(client:Client, a:int, b:int)-> int:
    async with client:
        result = await client.call_tool('add',{
            'a':a,
            'b':b
        })
        return result
    
async def main():
    result = await test_client(client, 5,8)
    print(result.content[0].text)

asyncio.run(main())