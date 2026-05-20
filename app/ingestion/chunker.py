from langchain_experimental.text_splitter import SemanticChunker

from app.services.embedding_service import get_embedding_model


def get_content_and_metadata(doc):
    # Case 1: LangChain Document object
    if hasattr(doc, "page_content"):
        return doc.page_content, doc.metadata

    # Case 2: normal dict with "content"
    if isinstance(doc, dict) and "content" in doc:
        return doc.get("content"), doc.get("metadata", {})

    # Case 3: normal dict with "page_content"
    if isinstance(doc, dict) and "page_content" in doc:
        return doc.get("page_content"), doc.get("metadata", {})

    return None, {}


def chunk_documents(documents):
    embeddings = get_embedding_model()

    splitter = SemanticChunker(embeddings)

    chunks = []

    for index, doc in enumerate(documents):
        content, metadata = get_content_and_metadata(doc)

        if not isinstance(content, str) or not content.strip():
            print(f"Skipping invalid document at index {index}")
            print("Document type:", type(doc))
            print("Document preview:", str(doc)[:300])
            continue

        split_docs = splitter.create_documents([content])

        print(f"Document {index} chunks created:", len(split_docs))

        for split in split_docs:
            chunks.append({
                "content": split.page_content,
                "metadata": metadata
            })

    print("Final total chunks:", len(chunks))

    return chunks