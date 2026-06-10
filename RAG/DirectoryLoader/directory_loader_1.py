from pathlib import Path
from langchain_community.document_loaders import DirectoryLoader, PDFPlumberLoader

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_PATH = f"{BASE_DIR}/files/DataScienceBooks"

loader = DirectoryLoader(
    path = DIR_PATH, 
    glob="*.pdf", 

    loader_cls=PDFPlumberLoader
    )

docs = loader.load()
print(docs)
print(f"Total Doc obj in the pdf:{len(docs)}")