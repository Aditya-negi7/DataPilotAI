from typing import TypedDict

class AgentState(TypedDict):
    question: str
    context: str
    answer: str


from src.ai.rag import retrieve_context, format_context

def retrieve_node(state: AgentState):
    results = retrieve_context(state["question"])
    context = format_context(results)
    state["context"] = context
    return state


from src.ai.prompts import build_rag_prompt
from src.ai.llm import generate_response

def llm_node(state: AgentState):

    prompt = build_rag_prompt(context=state["context"],query=state["question"])
    print("\n===== PROMPT =====\n")
    print(prompt)
    
    response = generate_response(prompt)

    state["answer"] = response

    return state

from langgraph.graph import StateGraph, START, END

builder = StateGraph(AgentState)   #Creates a graph using your state schema.
builder.add_node("retrieve", retrieve_node) #Adds the retrieve node.
builder.add_node("llm", llm_node)   #Adds the LLM node.
builder.add_edge(START, "retrieve") #Connects START → retrieve.
builder.add_edge("retrieve", "llm") #Connects retrieve → llm 
builder.add_edge("llm", END) #Connects llm → END.
graph = builder.compile() #Builds the executable graph.