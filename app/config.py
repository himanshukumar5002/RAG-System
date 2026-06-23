from dotenv import load_dotenv
import os

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
QDRANT_URL = os.getenv("QDRANT_URL")

CHUNK_SIZE = 4000
CHUNK_OVERLAP = 1000
COLLECTION_NAME = "rag_documents"