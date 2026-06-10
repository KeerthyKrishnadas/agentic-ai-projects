from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import CharacterTextSplitter
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_PATH = BASE_DIR / "files" / "Fake_College_Policy_Handbook.pdf"

loader = PyPDFLoader(file_path=DIR_PATH)
documents = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=10
)

chunks = splitter.split_documents(documents)

print("Number of chunks:", len(chunks))

print(chunks[0:2])