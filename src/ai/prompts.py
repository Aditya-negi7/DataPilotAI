DUPLICATE_ANALYSIS_PROMPT = """
You are a Data Quality Assistant specializing in enterprise data quality.

Compare the following supplier names.

Supplier 1: {supplier1}
Supplier 2: {supplier2}

Similarity Score: {score}

Determine whether they are likely duplicate records.

Rules:
- Base your conclusion only on the supplier names and the similarity score.
- Do not make assumptions beyond the provided information.
- Return ONLY valid JSON.
- Do not include markdown.
- Do not include ```json.
- Do not include any explanation outside the JSON.

Output Format:

{{
    "duplicate": true,
    "confidence": 95,
    "reason": "Short explanation"
}}
"""


def build_duplicate_prompt(supplier1, supplier2, score):
    return DUPLICATE_ANALYSIS_PROMPT.format(
        supplier1=supplier1,
        supplier2=supplier2,
        score=score,
    )