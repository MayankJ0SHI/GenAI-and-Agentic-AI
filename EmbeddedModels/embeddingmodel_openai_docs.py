from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(
    model="text-embedding-3-large",
    dimensions=32
)

document=[
    "What is capital of india",
    "Who is prime minister of india",
    "who is the holder of most century in the odi cricket"
]

result = embedding.embed_documents(document)

print(result)