

"""
Text Splitter Module

Responsible for splitting extracted documents into smaller
chunks using RecursiveCharacterTextSplitter.

Input:
    List of LangChain Document objects.

Output:
    List of chunked LangChain Document objects
    with preserved source metadata.

Used by:
    ingestion.py
"""
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from ..config import CHUNK_SIZE, CHUNK_OVERLAP


def split_documents(
    documents: list[Document],
    chunk_size: int = CHUNK_SIZE,
    chunk_overlap: int = CHUNK_OVERLAP
) -> list[Document]:

    # Validate whether documents are available
    if not documents:
        raise ValueError("No documents available for chunking.")

    # Validate chunk size
    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    # Validate chunk overlap
    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError(
            "Chunk overlap must be non-negative "
            "and smaller than chunk size."
        )

    # Initialize the recursive text splitter
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        add_start_index=True
    )

    # Split documents into smaller chunks
    chunked = splitter.split_documents(documents)

    # Return chunked documents
    return chunked


# Independently test document chunking
if __name__ == "__main__":

    from .document_loader import load_documents
    from ..config import PDF_PATH

    # Step 1: Load and parse the PDF
    documents = load_documents(PDF_PATH)

    print("Total documents before chunking:", len(documents))

    # Step 2: Pass documents to the text splitter
    chunked = split_documents(documents)

    print("Total documents after chunking:", len(chunked))

    # Step 3: Inspect the first five chunks
    for i, chunk in enumerate(chunked[:5], start=1):

        print(f"\n========== Chunk {i} ==========")

        print("Chunk Content:", chunk.page_content)

        print("Chunk Length:", len(chunk.page_content))

        print("Metadata:", chunk.metadata)


