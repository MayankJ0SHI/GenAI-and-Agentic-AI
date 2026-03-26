from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport
import asyncio

http_transport = StreamableHttpTransport(
    url='https://mcp.context7.com/mcp'
)
http_client = Client(http_transport)
print(http_client)


async def main():
    async with http_client as client:
        tools = await client.list_tools()
        # print(len(tools))
        # for tool in tools:
        #     print("Name: ",tool.name)
        #     print("Description: ",tool.description)
        
        response = await client.call_tool(
            "resolve-library-id",{
                'libraryName':'fastmcp',
                'query':'I want to create a new MCP Server using the fastmcp python framework'
            }
        )
        # print(response.content[0].text)
        
        docs = await client.call_tool("query-docs",{
            'libraryId':'/llmstxt/gofastmcp_llms-full_txt',
            'query':'I want to fetch the code snippets and the documentations',
            'tokens':5000
        })
        print(docs.content[0].text[:1000])

async def scikitLearn():
    async with http_client as client:
        response = await client.call_tool("resolve-library-id",{
            'libraryName':'scikit-learn',
            'query':'I want to use scikit learn package for building machine learning models'
        })
        # print(response.content[0].text[:1500])
        
        docs = await client.call_tool('query-docs',{
            "libraryId":'/scikit-learn/scikit-learn',
            "query":'I want to fetch the documentation of this package',
            'tokens':5000
        })
        print(docs.content[0].text[:1000])
        
        
asyncio.run((scikitLearn()))