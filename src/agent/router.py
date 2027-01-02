from src.agent.intent_classifier import classify_intent


def route_intent(state):
    return state["intent"]


def route_prompt(state):
    if state["intent"] == "compare":
        return "compare"

    return "rag"