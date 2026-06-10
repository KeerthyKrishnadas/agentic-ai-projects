from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

BASE_DIR = Path(__file__).resolve().parent.parent.parent
FILE_PATH = f"{BASE_DIR}/files/Fake_College_Policy_Handbook.pdf"

loader = PyPDFLoader(FILE_PATH)
docs = loader.load()
print(docs)
print(len(docs))