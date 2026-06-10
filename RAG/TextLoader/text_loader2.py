from langchain_community.document_loaders.text import TextLoader
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FILE_PATH = f"{BASE_DIR}/files/agentic_ai.txt"

from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate

model = ChatOllama(model="qwen3:0.6b")

prompt = ChatPromptTemplate.from_template(
    "Write a concise summary of the following:\n{context}"
)

parser = StrOutputParser()

loader = TextLoader(FILE_PATH, encoding="utf-8")
docs = loader.load()

chain = prompt | model | parser

result = chain.invoke({
    "context": docs[0].page_content
})

print(result)