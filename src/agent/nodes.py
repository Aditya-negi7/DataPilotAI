from src.agent.intent_classifier import classify_intent

def intent_node(state):

    question = state["question"]

    intent = classify_intent(question)

    state["intent"] = intent

    print(f"\nDetected Intent: {intent}")

    return state