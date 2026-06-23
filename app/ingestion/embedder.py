from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from app.config import OPENAI_API_KEY, QDRANT_URL, COLLECTION_NAME

def embed_and_store(chunks):
    """
    Takes chunked Document objects, embeds them using OpenAI,
    and stores them in Qdrant.
    """
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=OPENAI_API_KEY
    )

    vector_store = QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        url=QDRANT_URL,
        collection_name=COLLECTION_NAME
    )

    return vector_store