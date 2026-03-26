import asyncio
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

async def main():
    client = MultiServerMCPClient({
        "context7": {
            'url':'https://mcp.context7.com/mcp',
            'transport': 'streamable_http'
        },
        'mat-museum': {
            'command':'npx',
            'args': ['-y','metmuseum-mcp'],
            'transport': 'stdio'
        }
    })
    
    openai_model = ChatOpenAI(
        model='gpt-5-nano'
    )
    
    tools = await client.get_tools()
    
    checkpointer = InMemorySaver()
    
    config = {
        "configurable": {
            "thread_id":"conversation_id"
        }
    }
    
    agent = create_agent(
        model=openai_model,
        tools=tools,
        checkpointer=checkpointer
    )
    
    response = await agent.ainvoke(
        {
            "messages":[
                {"role": "system", "content":"You are a smart, useful agent with tools to access code library documentation and the Met Museum collection."},
                {"role": "user", "content": "Give a brief introduction of what you do and the tools you can access."},
            ]
        },
        config=config
    )
    
    print(response['messages'][-1].content)
    
    while(True):
        choice = input("""
                       Menu:
1. Ask the agent a question
2. Quit
Enter your choice (1 or 2): 
                       """)
        if choice == '1':
            print('Your question')
            query=input('> ')
            
            response = await agent.ainvoke(
                {"messages": query},
                config=config
            )
            print(response['messages'][-1].content)
        else:
            print('Goodbye!!!!')
            break

if __name__ == '__main__':
    asyncio.run(main())