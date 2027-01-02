from .vector_store import create_collection


def search_suppliers(query_embedding, n_results=5):
    collection = create_collection()
    results = collection.query(
    query_embeddings=[query_embedding],n_results=n_results)
    print("\n===== RETRIEVAL RESULTS =====")
    return results