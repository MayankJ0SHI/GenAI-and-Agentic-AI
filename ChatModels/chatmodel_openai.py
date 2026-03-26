from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

model = ChatOpenAI(
    model="gpt-4",
    temperature=0,
    max_completion_tokens=500
)

result = model.invoke("Write a code for verifying if an array is Mountain array or not in java.")

print(result.content)