from qdrant_client import QdrantClient
from langchain_qdrant import QdrantVectorStore
from langchain_core.documents import Document

from .config import (
    QDRANT_API_KEY,
    QDRANT_CLUSTER_ENDPOINT,
    QDRANT_COLLECTION_NAME
    )

from .embeddings import get_embeddings

# QdrantClient is a Python client that allows our application to communicate with the Qdrant server
def get_client()-> QdrantClient():
    
    client = QdrantClient(
        url = QDRANT_CLUSTER_ENDPOINT,
        api_key = QDRANT_API_KEY
    )
    
    return client 


# QdrantVectorStore

def get_vector_store() -> QdrantVectorStore:
    
    # Initialize Qdrant client
    client = get_client()
    
    # Initialize embedding model
    embeddings = get_embeddings()
    
    vector_store = QdrantVectorStore(
        client = client,
        collection_name=QDRANT_COLLECTION_NAME,
        embedding = embeddings
        
    )
    
    return vector_store


def store_documents(
    documents: list[Document]
) -> list[str]:

    # Validate whether documents are available
    if not documents:
        raise ValueError("No documents available for storage.")

    # Initialize vector store
    vector_store = get_vector_store()

    # Generate embeddings and store documents in Qdrant
    stored_ids = vector_store.add_documents(
        documents=documents
    )

    # Return stored point IDs
    return stored_ids



