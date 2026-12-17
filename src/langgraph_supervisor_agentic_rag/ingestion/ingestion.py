"""
Data Ingestion Module 

Responsible for coordinating the complete document to ingestion pipeline

Responsibilities:
1.Load and pare the PDF documents
2.split documents into smaller chunks 
3.generate embeddings and store them in qdrant 
4. verify the stored point count

Input:
    PDF file path from config.py.

Output:
    List of stored Qdrant point IDs.

Execution:
    Run this module to populate the knowledge base.
    
    
"""


from ..config import PDF_PATH, QDRANT_COLLECTION_NAME
from .document_loader import load_documents
from .text_splitter import split_documents
from .vector_store import store_documents, get_client


def ingest_documents() -> list[str]:
    
    print("\n========== Starting Data Ingestion ==========")
    
    # Step 1: Initialize Qdrant client
    client = get_client()
    
    # check the existing collection count
    existing_count = client.count(
        collection_name = QDRANT_COLLECTION_NAME,
        exact=True
    )
    print("Existing points:", existing_count)
    
    # Prevent accidental duplicate ingestion
    if existing_count.count>0:
        raise ValueError(
            "Collection already contains points. "
            "Verify existing data before running ingestion again."
        )
        
    
    # Step 2: Load and parse the PDF
    print("\nLoading PDF document...")

    documents = load_documents(PDF_PATH)

    print("Total documents loaded:", len(documents))

    # Step 3: Split documents into chunks
    print("\nSplitting documents into chunks...")

    chunked = split_documents(documents)

    print("Total chunks generated:", len(chunked))

    # Step 4: Generate embeddings and store in Qdrant
    print("\nGenerating embeddings and storing in Qdrant...")
    
    stored_ids = store_documents(chunked)

    print("Total stored point IDs:", len(stored_ids))
    
    
    # Step 5: Verify the total points in Qdrant
    total_points = client.count(
        collection_name=QDRANT_COLLECTION_NAME,
        exact=True
    ).count

    print("\n========== Ingestion Summary ==========")

    print("Collection name:", QDRANT_COLLECTION_NAME)
    print("Documents loaded:", len(documents))
    print("Chunks generated:", len(chunked))
    print("Stored point IDs:", len(stored_ids))
    print("Total points in Qdrant:", total_points)
    
    
    # Step 6: Validate ingestion results
    if len(chunked) != len(stored_ids):
        raise RuntimeError("Some chunks were not stored.")

    if total_points != len(chunked):
        raise RuntimeError("Qdrant point count mismatch.")

    print("\nData ingestion completed successfully!")

    return stored_ids



if __name__ == "__main__":
    ingest_documents()