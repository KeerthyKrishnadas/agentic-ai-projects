from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_PATH = BASE_DIR / "files" / "DataScienceBooks"

total_docs = 0

for pdf_file in DIR_PATH.glob("*.pdf"):
    print(f"\nLoading: {pdf_file.name}")

    loader = PyPDFLoader(str(pdf_file))

    page_count = 0

    for doc in loader.lazy_load():
        page_count += 1
        total_docs += 1

        # Uncomment to see page contents
        # print(doc.page_content[:100])

    print(f"Pages loaded: {page_count}")

print(f"\nTotal Document Objects: {total_docs}")