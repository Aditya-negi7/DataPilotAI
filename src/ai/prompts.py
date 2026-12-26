RAG_PROMPT = """
You are an Enterprise Supplier Assistant.

Answer the user's question ONLY using the retrieved supplier information.

If the answer cannot be found in the retrieved context, say:
"I couldn't find that information in the supplier database."

Retrieved Context:
{context}

User Question:
{query}

Answer:
"""


def build_rag_prompt(context, query):

    return RAG_PROMPT.format(
        context=context,
        query=query
    )