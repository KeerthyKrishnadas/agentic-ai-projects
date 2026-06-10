from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FILE_PATH = f"{BASE_DIR}/files/sample.txt"

loader = TextLoader(FILE_PATH, encoding="utf-8")
docs = loader.load()

story = docs[0].page_content

print("Story:")
print(story)

model = ChatOllama(
    model="qwen3:0.6b",
    temperature=0
)

prompt = ChatPromptTemplate.from_template("""
Convert the following story into a short happy poem.

Rules:
- Keep the same characters.
- Mention the main events from the story.
- Do not create a completely new story.
- Keep the poem short.

Story:
{context}
""")

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({
    "context": story
})

print("\nPoem:")
print(result)