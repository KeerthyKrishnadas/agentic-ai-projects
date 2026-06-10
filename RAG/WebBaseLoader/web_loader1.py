import dotenv

from langchain_community.document_loaders import WebBaseLoader
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

# Load environment variables
dotenv.load_dotenv()

# Create LLM
model = ChatGroq(model="llama-3.3-70b-versatile")

# URL
url = "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"

# Load web page
loader = WebBaseLoader(url)
documents = loader.load()

# Extract page content
content = documents[0].page_content

# Prompt Template
prompt = PromptTemplate(
    template="""
Answer the following question based on the given context.

Context:
{context}

Question:
{question}
""",
    input_variables=["context", "question"]
)

# Output parser
parser = StrOutputParser()

# Chain
chain = prompt | model | parser

# Invoke
response = chain.invoke({
    "context": content,
    "question": "What is Retrieval-Augmented Generation?"
})

print(response)