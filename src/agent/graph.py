from langgraph.graph import StateGraph, START, END

from src.agent.state import AgentState
from src.agent.nodes import intent_node
from src.agent.router import route_intent, route_prompt

from src.agent.prompt_nodes import (
    rag_prompt_node,
    compare_prompt_node,
)

from src.ai.rag import retrieve_context, format_context
from src.ai.llm import generate_response


# -------------------------
# Retrieve Node
# -------------------------
def retrieve_node(state: AgentState):

    results = retrieve_context(state["question"])

    context = format_context(results)

    state["context"] = context

    return state


# -------------------------
# Generic LLM Node
# -------------------------
def llm_node(state: AgentState):

    print("\n===== PROMPT =====\n")
    print(state["prompt"])

    response = generate_response(state["prompt"])

    state["answer"] = response

    return state


# -------------------------
# Build Graph
# -------------------------
builder = StateGraph(AgentState)

builder.add_node("intent", intent_node)

builder.add_node("retrieve", retrieve_node)

builder.add_node("rag_prompt", rag_prompt_node)

builder.add_node("compare_prompt", compare_prompt_node)

builder.add_node("llm", llm_node)


# -------------------------
# Graph Flow
# -------------------------

builder.add_edge(START, "intent")

builder.add_conditional_edges(
    "intent",
    route_intent,
    {
        "search": "retrieve",
        "rag": "retrieve",
        "compare": "retrieve",
    }
)

builder.add_conditional_edges(
    "retrieve",
    route_prompt,
    {
        "rag": "rag_prompt",
        "compare": "compare_prompt",
    }
)

builder.add_edge("rag_prompt", "llm")

builder.add_edge("compare_prompt", "llm")

builder.add_edge("llm", END)


graph = builder.compile()