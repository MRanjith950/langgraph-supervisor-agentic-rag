"""Run the ingestion pipeline with python -m langgraph_supervisor_agentic_rag.ingestion."""

from .ingestion import ingest_documents

if __name__ == "__main__":
    ingest_documents()
