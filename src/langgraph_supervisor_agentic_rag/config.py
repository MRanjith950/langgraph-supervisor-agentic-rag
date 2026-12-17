from dotenv import load_dotenv
import os 

# Load Environment variables from .env 
load_dotenv()


# =====================================
# Hugging Face Configuration
# =====================================

HUGGING_FACE_API  = os.getenv("HF_TOKEN")



# =====================================
# Embedding Model Configuration  
# =====================================

EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL")
EMBEDDING_DIMENSION = int(os.getenv("EMBEDDING_DIMENSION", "384"))


# =====================================
# Qdrant Configuration
# =====================================

QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")
QDRANT_CLUSTER_ENDPOINT = os.getenv("QDRANT_CLUSTER_ENDPOINT")
QDRANT_COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME")


# =====================================
# Document Configuration
# =====================================

PDF_PATH = os.getenv("PDF_PATH")



# =====================================
# Chunking Configuration
# =====================================

CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "1000"))

CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "200"))


# =====================================
# Retrieval Configuration
# =====================================

TOP_K = int(os.getenv("TOP_K", "5"))