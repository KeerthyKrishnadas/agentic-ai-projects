from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_PATH = BASE_DIR / "files" / "Fake_College_Policy_Handbook.pdf"

loader = PyPDFLoader(file_path=DIR_PATH)
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("Number of chunks:", len(chunks))

print(chunks[0].page_content)