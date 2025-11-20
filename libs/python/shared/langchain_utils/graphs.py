"""LangGraph workflow utilities."""

from typing import TypedDict, Annotated
from langgraph.graph import StateGraph, END

class AgentState(TypedDict):
    """State for LangGraph agent."""
    messages: list
    context: dict

def create_example_graph():
    """Create an example LangGraph workflow."""
    workflow = StateGraph(AgentState)

    def process_input(state: AgentState):
        """Process initial input."""
        return state

    def generate_response(state: AgentState):
        """Generate AI response."""
        return state

    workflow.add_node("process", process_input)
    workflow.add_node("generate", generate_response)

    workflow.set_entry_point("process")
    workflow.add_edge("process", "generate")
    workflow.add_edge("generate", END)

    return workflow.compile()
