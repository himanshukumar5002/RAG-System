from qdrant_client import QdrantClient
from app.config import QDRANT_URL, COLLECTION_NAME

from app.ingestion.loader import load_file
from app.ingestion.splitter import split_documents
from app.ingestion.embedder import embed_and_store
from app.retrieval.retriever import get_relevant_chunks
from app.generation.llm import generate_answer

def collection_already_exists():
    client = QdrantClient(url=QDRANT_URL)
    if client.collection_exists(COLLECTION_NAME):
        count = client.count(COLLECTION_NAME).count
        return count > 0
    return False

def ingest_pdf():
    if collection_already_exists():
        print("Collection already has data. Skipping ingestion.\n")
        return
    print("Loading and processing PDF...")
    docs = load_file()
    chunks = split_documents(docs)
    embed_and_store(chunks)
    print(f"Ingestion complete. {len(chunks)} chunks stored in Qdrant.\n")

def chat_loop():
    print("Ask questions about your document. Type 'exit' to quit.\n")
    while True:
        query = input("You: ")
        if query.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        chunks = get_relevant_chunks(query, k=8)
        answer = generate_answer(query, chunks)
        print(f"\nBot: {answer}\n")


if __name__ == "__main__":
    ingest_pdf()
    chat_loop()