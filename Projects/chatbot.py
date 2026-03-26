from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, AIMessage, HumanMessage
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

model = ChatOpenAI()
chat_prompt_template = ChatPromptTemplate([
    ('system','You are an helpful ${domain} assistant'),
    ('human','${query}')
])

chat_history=[]

while True:
    user_input = input("You: ")
    domain = "Java"
    prompt=chat_prompt_template.invoke({'domain':domain,'query':user_input})
    
    chat_history.append(HumanMessage(content=str(prompt)))
    if user_input == 'exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))
    print("AI: ",result.content)

print(chat_history)