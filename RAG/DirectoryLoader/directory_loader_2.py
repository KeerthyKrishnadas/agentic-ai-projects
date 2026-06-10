from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_PATH = BASE_DIR / "files" / "DataScienceBooks"

all_docs = []

for pdf_file in DIR_PATH.glob("*.pdf"):
    print(f"Loading: {pdf_file.name}")

    loader = PyPDFLoader(str(pdf_file))
    docs = loader.lazy_load() #load()

    for doc in docs:
        print(doc.metadata,flush = True)

    #print(f"Pages loaded: {len(docs)}")
    #all_docs.extend(docs)

#print("\nTotal Document Objects:", len(all_docs))