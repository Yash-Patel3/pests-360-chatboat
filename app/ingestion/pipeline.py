import os

from app.ingestion.extract_zip import extract_zip
from app.ingestion.loader import load_documents
from app.ingestion.chunker import chunk_documents

from app.db.vector_store import store_in_qdrant


def run_ingestion(zip_file_path):

    zip_name = os.path.splitext(
        os.path.basename(zip_file_path)
    )[0]

    extract_path = f"extracted/{zip_name}"

    print("STEP 1: Extracting ZIP...")
    extract_zip(zip_file_path, extract_path)

    print("STEP 2: Loading documents...")
    docs = load_documents(extract_path)

    print(f"Documents loaded: {len(docs)}")

    print("STEP 3: Chunking documents...")
    chunks = chunk_documents(docs)

    print(f"Chunks created: {len(chunks)}")

    print("STEP 4: Storing embeddings in Qdrant...")
    store_in_qdrant(chunks)

    print("INGESTION COMPLETED")