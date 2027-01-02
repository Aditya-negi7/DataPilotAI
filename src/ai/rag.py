from src.ai.embeddings import get_embedding
from src.retrieval.retriever import search_suppliers
from src.ai.prompts import build_rag_prompt
from src.ai.llm import generate_response


def retrieve_context(query):

    query_embedding = get_embedding(query)

    results = search_suppliers(query_embedding)

    return results


def format_context(results):
    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    context = "Retrieved Suppliers\n\n"

    for i, (document, metadata) in enumerate(zip(documents, metadatas), start=1):
        context += (
            f"Supplier #{i}\n"
            f"-----------------\n"
            f"Name    : {document}\n"
            f"Country : {metadata.get('country', 'Unknown')}\n"
            f"Status  : {metadata.get('status', 'Unknown')}\n\n"
)

    return context


def answer_question(query):

    results = retrieve_context(query)

    context = format_context(results)

    prompt = build_rag_prompt(
        context=context,
        query=query
    )

    answer = generate_response(prompt)

    return answer