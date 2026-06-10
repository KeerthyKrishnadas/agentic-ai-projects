from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Load environment variables from .env
load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FILE_PATH = f"{BASE_DIR}/files/agentic_ai.txt"

loader = TextLoader(FILE_PATH, encoding="utf-8")
docs = loader.load()

model = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

prompt = ChatPromptTemplate.from_template(
    "Write a concise summary of the following:\n{context}"
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({
    "context": docs[0].page_content
})

print(result)