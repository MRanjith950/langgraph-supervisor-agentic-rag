
"""
Document Loader Module

Responsible for loading and parsing PDF documents
from the knowledge base using PyMuPDFLoader.

Input:
    PDF file path.

Output:
    List of LangChain Document objects containing
    extracted text and metadata.

Used by:
    ingestion.py
"""

from pathlib import Path

from langchain_community.document_loaders import PyMuPDFLoader
from langchain_core.documents import Document

# Import PDF path from centralized configuration
from ..config import PDF_PATH


def load_documents(pdf_path: str) -> list[Document]:

    # Convert string into a Path object
    path = Path(pdf_path)

    # Validate whether the PDF exists
    if not path.is_file():
        raise FileNotFoundError(
            f"PDF file not found: {path}"
        )

    # Validate the file extension
    if path.suffix.lower() != ".pdf":
        raise ValueError(
            "Only PDF files are supported."
        )

    # Initialize the document loader
    loader = PyMuPDFLoader(str(path))

    # Load and parse the PDF
    documents = loader.load()

    # Return extracted documents
    return documents


# Test the document loader independently
if __name__ == "__main__":

    documents = load_documents(PDF_PATH)

    print("PDF loaded successfully!")
    print("Total documents:", len(documents))

    if documents:
        print("\nFirst Page Content:")
        print(documents[0].page_content[:500])

        print("\nFirst Page Metadata:")
        print(documents[0].metadata)


