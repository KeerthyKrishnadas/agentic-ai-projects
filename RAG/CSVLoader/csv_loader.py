import dotenv

from pathlib import Path
from langchain_community.document_loaders import CSVLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

# Load environment variables
dotenv.load_dotenv()

# Create LLM
model = ChatGroq(model="llama-3.3-70b-versatile")

# Load CSV file
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DIR_PATH = BASE_DIR / "files" / "Social_Network_Ads.csv"

loader = CSVLoader(file_path=DIR_PATH, encoding="utf-8")
documents = loader.load()

# Print number of documents
print("Number of documents:", len(documents))

# Print first 2 documents
print("\nDocument 1:")
print(documents[0].page_content)

print("\nDocument 2:")
print(documents[1].page_content)

# Prompt Template
prompt = PromptTemplate(
    template="""
Analyze the following record from the Social Network Ads dataset.

Record:
{record}

Give a short explanation of the data.
""",
    input_variables=["record"]
)

# Parser
parser = StrOutputParser()

# Chain
chain = prompt | model | parser

# Invoke
response = chain.invoke({
    "record": documents[0].page_content
})

print("\nLLM Response:")
print(response)