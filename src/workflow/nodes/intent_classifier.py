from src.workflow.state import ChatState


SYMPTOM_KEYWORDS = ["i have", "fever", "cold", "cough", "pain", "headache", "nausea", "vomit", "dizzy"]


def classify_intent(state: ChatState) -> ChatState:
    text = state.get("cleaned_input", "").lower()

    # If history already exists and not done → stay in history mode
    history = state.get("history")
    if history and not state.get("done", False):
        state["intent"] = "history"
        return state

    # New input: if it looks like symptoms → start history
    if any(k in text for k in SYMPTOM_KEYWORDS):
        state["intent"] = "history"
    else:
        state["intent"] = "health"

    return state
