from importlib.resources import path

from langchain_community.document_loaders.text import TextLoader
from pathlib import Path

#with open(Path("D:/Internship/files/agentic_ai.txt"), 'r') as file:
#    text = file.read()
#loader = TextLoader(text)
#documents = loader.load()
#print(documents)

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FILE_PATH = f"{BASE_DIR}/files/agentic_ai.txt"

loader = TextLoader(FILE_PATH,encoding='utf-8') 
# load() fn load txt to document object , which is langchain doc object
documents = loader.load()
print(documents, "\n\n\n", "*"*100, "\n\n")
print(f"length of documents: {len(documents)}")
print("\n\n\n`", "*"*100, "\n\n")
print(documents[0].page_content, "\n\n")
print(documents[0].metadata)

