from src.workflow.state import ChatState

SEVERE_KEYWORDS = [
    "chest pain",
    "difficulty breathing",
    "shortness of breath",
    "severe bleeding",
    "loss of consciousness",
    "stroke",
    "heart attack",
]


def safety_check(state: ChatState) -> ChatState:
    text = state.get("cleaned_input", "").lower()
    intent = state.get("intent", "health")
    base = state.get("response", "")

    urgent = ""
    if any(k in text for k in SEVERE_KEYWORDS):
        urgent = (
            "\n\n⚠️ Your symptoms may be serious. "
            "Please seek urgent medical attention or contact a doctor immediately."
        )

    # Only attach the generic disclaimer for:
    # - health answers
    # - or when history collection is done
    generic = ""
    if intent == "health" or state.get("done", False):
        generic = (
            "\n\nℹ️ This information is general and not a diagnosis. "
            "Please consult a healthcare professional for personalized advice."
        )

    state["response"] = base + urgent + generic
    return state
