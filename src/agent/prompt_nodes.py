from src.ai.prompts import build_rag_prompt
from src.ai.compare_prompt import build_compare_prompt


def rag_prompt_node(state):

    state["prompt"] = build_rag_prompt(
        context=state["context"],
        query=state["question"],
    )

    return state


def compare_prompt_node(state):

    state["prompt"] = build_compare_prompt(
        context=state["context"],
        query=state["question"],
    )

    return state