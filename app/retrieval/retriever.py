from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from app.config import OPENAI_API_KEY, QDRANT_URL, COLLECTION_NAME

def get_relevant_chunks(query,k=4):
   
    embeddings = OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=OPENAI_API_KEY
    )

    vector_store = QdrantVectorStore.from_existing_collection(
        embedding=embeddings,
        url=QDRANT_URL,
        collection_name=COLLECTION_NAME
    )

    results = vector_store.similarity_search(query, k=k)
    return results