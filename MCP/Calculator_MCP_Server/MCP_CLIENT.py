from fastmcp.client import StreamableHttpTransport
from fastmcp import Client
import asyncio

PORT=8000

transport_http = StreamableHttpTransport(
    url=f"http://127.0.0.1:{PORT}/mcp"
)

http_client = Client(transport_http)

async def test_client_http(client: Client, a: int, b: int)-> int:
    async with client:
        response = await client.call_tool('add',{
            'a': a,
            'b': b
        })
        return response
    
async def main():
    response = await test_client_http(http_client, 5,7)
    print(response.content[0].text)
    

if __name__=='__main__':
    asyncio.run(main())