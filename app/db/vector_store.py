from langchain_qdrant import QdrantVectorStore
from langchain.schema import Document
from dotenv import load_dotenv
import os

from app.services.embedding_service import get_embedding_model

load_dotenv()

QDRANT_URL = os.getenv("QDRANT_URL")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")

COLLECTION_NAME = "rag_collection"


def store_in_qdrant(chunks):

    docs = []

    for chunk in chunks:
        docs.append(
            Document(
                page_content=chunk["content"],
                metadata=chunk["metadata"]
            )
        )

    print("Chunks created:", len(docs))

    QdrantVectorStore.from_documents(
        documents=docs,
        embedding=get_embedding_model(),
        url=QDRANT_URL,
        api_key=QDRANT_API_KEY,
        collection_name=COLLECTION_NAME
    )

    print("Documents stored successfully in Qdrant Cloud")