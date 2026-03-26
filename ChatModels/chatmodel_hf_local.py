import os
os.environ['HF_HOME'] = 'E:/huggingface_cache'

from huggingface_hub import login
login("HUGGINGFACE_KEY")

from langchain_huggingface import HuggingFacePipeline, ChatHuggingFace
from transformers import AutoTokenizer, AutoModelForCausalLM,pipeline
from langchain_core.messages import HumanMessage

model_id='TinyLlama/TinyLlama-1.1B-Chat-v1.0'

tokenizer = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id)

pipelineForLocalHf = pipeline(
    "text-generation",
    tokenizer=tokenizer,
    model=model,
    max_new_tokens=256
)

llm = HuggingFacePipeline(pipeline=pipelineForLocalHf)
agent = ChatHuggingFace(llm=llm,model_id=model_id)

result = agent.invoke("What is the capital of india")
print(result.content)

