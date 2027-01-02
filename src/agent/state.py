from typing import TypedDict

class AgentState(TypedDict):
    question: str
    context: str
    prompt: str
    answer: str
    intent: str