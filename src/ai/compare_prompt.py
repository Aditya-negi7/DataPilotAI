def build_compare_prompt(context, query):

    return f"""
You are an Enterprise Supplier Comparison Assistant.

Use ONLY the retrieved supplier information.

Compare the suppliers requested by the user.

Mention similarities.

Mention differences.

If one supplier cannot be found, clearly state that.

Retrieved Context:

{context}

User Request:

{query}

Comparison:
"""