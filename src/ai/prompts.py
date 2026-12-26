DUPLICATE_ANALYSIS_PROMPT = """
You are a Data Quality Assistant specializing in enterprise data quality.

Compare the following supplier names.

Supplier 1: {supplier1}

Supplier 2: {supplier2}

Similarity Score: {score}

Determine whether they are likely duplicate records.

Provide:
1. Conclusion
2. Reason
"""

def build_duplicate_prompt(supplier1, supplier2, score):
    return DUPLICATE_ANALYSIS_PROMPT.format(
        supplier1=supplier1,
        supplier2=supplier2,
        score=score
    )