
"""
Embedding Module

Responsible for initializing a local Hugging Face
embedding model and converting text into numerical vectors.

Input:
    Text chunks or user queries.

Output:
    Numerical embedding vectors.

Used by:
    vector_store.py
    retriever.py
"""

from langchain_huggingface import HuggingFaceEmbeddings

from ..config import (
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSION
)


def get_embeddings() -> HuggingFaceEmbeddings:

    if not EMBEDDING_MODEL:
        raise ValueError("EMBEDDING_MODEL is missing.")

    # Download the model on first use, then run embeddings locally.
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    # Return the embedding model client
    return embeddings


# Independently test embedding generation
if __name__ == "__main__":

    from ..config import PDF_PATH
    from .document_loader import load_documents
    from .text_splitter import split_documents

    # Step 1: Load and parse the PDF
    documents = load_documents(PDF_PATH)

    print("Total documents:", len(documents))

    # Step 2: Split documents into chunks
    chunked = split_documents(documents)

    print("Total chunks:", len(chunked))

    # Step 3: Select the first three chunks
    sample_chunks = chunked[:3]

    # Step 4: Extract text from Document objects
    texts = [chunk.page_content for chunk in sample_chunks]

    # Step 5: Initialize the embedding model
    embeddings = get_embeddings()

    # Step 6: Generate embedding vectors
    vectors = embeddings.embed_documents(texts)

    print("\nTotal embedding vectors:", len(vectors))

    # Step 7: Inspect generated vectors
    for i, vector in enumerate(vectors, start=1):

        print(f"\n========== Embedding {i} ==========")

        print("Vector type:", type(vector))

        print("Vector dimension:", len(vector))

        print("First 10 values:", vector[:10])

    # Step 8: Validate embedding count
    assert len(vectors) == len(texts), (
        "Embedding count does not match chunk count."
    )

    # Step 9: Validate embedding dimensions
    assert all(
        len(vector) == EMBEDDING_DIMENSION
        for vector in vectors
    ), "Embedding dimension mismatch."

    print("\nAll document embedding validations passed!")

    # Step 10: Test query embedding
    question = "What are the credit card delinquency trends?"

    query_vector = embeddings.embed_query(question)

    print("\nQuery:", question)
    print("Query vector dimension:", len(query_vector))
    print("First 10 values:", query_vector[:10])

    assert len(query_vector) == EMBEDDING_DIMENSION, (
        "Query embedding dimension mismatch."
    )

    print("\nAll embedding tests passed successfully!")
