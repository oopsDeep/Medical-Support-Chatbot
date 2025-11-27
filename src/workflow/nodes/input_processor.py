from src.workflow.state import ChatState
from src.utils.text_cleaning import clean_text


def process_input(state: ChatState) -> ChatState:
    msg = state.get("user_message", "")
    state["cleaned_input"] = clean_text(msg)
    return state
