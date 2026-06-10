from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage

#Create a ChatOllama instance with the specified model
llm = ChatOllama(model="qwen3:0.6b", temperature = 0)

#send a message to the model and print the response
response = llm.invoke([HumanMessage(content="Explain RAG in one paragraph")])
print(response.content)

