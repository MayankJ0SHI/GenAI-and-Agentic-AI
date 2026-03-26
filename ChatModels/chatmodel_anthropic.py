from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(
    model_name="claude-opus-4-20250514"
)

result = model.invoke("What is capital of india")

print(result.content)