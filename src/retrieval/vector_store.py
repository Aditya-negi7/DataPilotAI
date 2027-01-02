import chromadb

client = chromadb.PersistentClient(path="./chroma_db")


def create_collection():
    return client.get_or_create_collection(
        name="suppliers"
    )


def add_supplier(
    collection,
    supplier_id,
    document,
    embedding,
    metadata
):
    collection.upsert(
        ids=[supplier_id],
        documents=[document],
        embeddings=[embedding],
        metadatas=[metadata]
    )