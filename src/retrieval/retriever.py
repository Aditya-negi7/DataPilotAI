from .vector_store import create_collection


def search_suppliers(query_embedding, top_k=5):
    collection = create_collection()

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k
    )

    return results