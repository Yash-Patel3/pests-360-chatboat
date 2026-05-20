from langchain_qdrant import QdrantVectorStore

from app.services.embedding_service import get_embedding_model

COLLECTION_NAME = "rag_collection"


def get_retriever():

    vectorstore = QdrantVectorStore.from_existing_collection(
        embedding=get_embedding_model(),
        path="qdrant_storage",
        collection_name=COLLECTION_NAME
    )

    retriever = vectorstore.as_retriever(
        search_kwargs={"k": 5}
    )

    return retriever