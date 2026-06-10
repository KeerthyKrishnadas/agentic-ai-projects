from langchain_text_splitters import CharacterTextSplitter

text = """
Retrieval-Augmented Generation (RAG) is a technique that enhances the capabilities of Large Language Models (LLMs) by combining information retrieval with text generation. Instead of relying solely on the knowledge stored in the model during training, RAG retrieves relevant information from external sources such as documents, websites, databases, or knowledge bases and provides it as context to the model. This allows the model to generate more accurate, up-to-date, and context-aware responses. RAG is particularly useful when dealing with domain-specific knowledge or information that changes frequently.

A typical RAG system consists of several components, including document loaders, text splitters, embedding models, vector databases, retrievers, and an LLM. Documents are first loaded and divided into smaller chunks, which are then converted into vector embeddings and stored in a vector database. When a user asks a question, the retriever searches for the most relevant chunks and passes them to the LLM as context. The LLM then generates a response based on both the retrieved information and its own reasoning abilities. This approach reduces hallucinations, improves answer quality, and enables AI applications such as chatbots, question-answering systems, and enterprise knowledge assistants.
"""

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=10,
    separator=""
)

result = splitter.split_text(text)

print("Number of chunks:", len(result))

for i, chunk in enumerate(result, start=1):
    print(chunk)
    