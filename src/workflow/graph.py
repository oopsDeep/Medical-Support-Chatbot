from langgraph.graph import StateGraph, END
from src.workflow.state import ChatState

from src.workflow.nodes.input_processor import process_input
from src.workflow.nodes.intent_classifier import classify_intent
from src.workflow.nodes.health_q_handler import handle_health_q
from src.workflow.nodes.history_intake_handler import handle_history_intake
from src.workflow.nodes.data_extraction import extract_data
from src.workflow.nodes.safety_checker import safety_check
from src.workflow.nodes.output_generator import generate_output


def route_intent(state: ChatState) -> str:
    return state.get("intent", "health")


def build_graph():
    graph = StateGraph(ChatState)

    graph.add_node("input", process_input)
    graph.add_node("intent", classify_intent)
    graph.add_node("health", handle_health_q)
    graph.add_node("extract", extract_data)
    graph.add_node("history", handle_history_intake)
    graph.add_node("safety", safety_check)
    graph.add_node("output", generate_output)

    graph.set_entry_point("input")

    graph.add_edge("input", "intent")

    graph.add_conditional_edges(
        "intent",
        route_intent,
        {
            "health": "health",
            "history": "extract",
        },
    )

    # health path
    graph.add_edge("health", "safety")

    # history path
    graph.add_edge("extract", "history")
    graph.add_edge("history", "safety")

    graph.add_edge("safety", "output")
    graph.add_edge("output", END)

    return graph.compile()
