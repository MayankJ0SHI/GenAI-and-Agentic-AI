from fastmcp import Client
from fastmcp.client.transports import StdioTransport
import asyncio

stdio_transport = StdioTransport(
    command='npx',
    args = ['-y','@upstash/context7-mcp']
)

# print(stdio_transport)

stdio_client = Client(stdio_transport)
# print(stdio_client)

async def main():
    async with stdio_client as client:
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
    async with stdio_client as client:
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