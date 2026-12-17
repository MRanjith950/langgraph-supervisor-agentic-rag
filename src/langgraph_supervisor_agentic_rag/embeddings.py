"""
Embedding Module

Responsible for initializing the Hugging Face hosted
embedding model and converting text into numerical vectors.

Input:
    Text chunks or user queries.

Output:
    Numerical embedding vectors.

Used by:
    vector_store.py
    retriever.py
"""

from .config import EMBEDDING_MODEL, EMBEDDING_DIMENSION


