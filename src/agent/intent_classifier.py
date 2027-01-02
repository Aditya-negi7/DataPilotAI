INTENT_KEYWORDS = {
    "compare": ["compare","comparison","difference","vs","versus",],
    "duplicate": ["duplicate","duplicate supplier","same supplier",],
    "search": ["find","search","show","list",],
}

def classify_intent(question: str):
    question = question.lower()

    for intent, keywords in INTENT_KEYWORDS.items():
        if any(keyword in question for keyword in keywords):
            return intent

    return "rag"