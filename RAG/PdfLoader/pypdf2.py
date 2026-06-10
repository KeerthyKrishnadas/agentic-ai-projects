from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FILE_PATH = f"{BASE_DIR}/files/Fake_College_Policy_Handbook.pdf"

loader = PyPDFLoader(FILE_PATH)
docs = loader.load()
print(docs)
print(len(docs))

print(f"First document content:\n{docs[0].page_content}\n\n")
print(f"\n\nThird document content:\n{docs[2].page_content}\n\n")