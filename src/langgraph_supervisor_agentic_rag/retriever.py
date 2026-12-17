"""
Retriever Module

Responsible for retrieving relevant documents
from the existing Qdrant vector database.

Responsibilities:
    1. Initialize the vector store.
    2. Configure Top-K retrieval.
    3. Retrieve relevant documents based on a user query.

Input:
    User question as a string.

Output:
    List of relevant LangChain Document objects.

Used by:
    nodes/rag.py
"""


from .config import TOP_K
from langchain_core.documents import Document 
from langchain_core.vectorstores import VectorStoreRetriever
from .ingestion.vector_store import get_vector_store

def get_retriever() -> VectorStoreRetriever:
    
    # initializing the existing qdrant vector store 
    vector_store  = get_vector_store()
    
    # Configuring similarity-based retrieval
    
    retriever = vector_store.as_retriever(
        search_type = "similarity",
        search_kwargs={"k": TOP_K}
    )
    
    return retriever

def retrieve_documents(question: str) -> list[Document]:

    # Validate the user question
    if not question.strip():
        raise ValueError("User question cannot be empty.")

    # Initialize the retriever
    retriever = get_retriever()

    # Retrieve relevant documents from Qdrant
    documents = retriever.invoke(question)

    return documents



