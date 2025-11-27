from src.workflow.state import ChatState
from src.schemas.medical_history import MedicalHistory

INTAKE_QUESTIONS = [
    "What is your age?",
    "What is your gender?",
    "How long have you had these symptoms?",
    "Do you have any allergies?",
    "What medications are you currently taking?",
    "Do you have any past medical conditions (for example, diabetes, hypertension, asthma)?",
]


def handle_history_intake(state: ChatState) -> ChatState:
    """Ask the next appropriate history question or finish."""
    history = state.get("history")

    if history is None:
        # Should not happen, extract_data creates it.
        history = MedicalHistory()
        state["history"] = history

    # If we've asked all questions, mark done and give a short summary message
    if history.step >= len(INTAKE_QUESTIONS):
        state["done"] = True
        summary = (
            f"Summary: {history.age}-year-old {history.gender or 'person'} "
            f"with symptoms {', '.join(history.symptoms) or 'unspecified symptoms'}, "
            f"duration: {history.duration or 'not specified'}, "
            f"allergies: {', '.join(history.allergies) or 'none reported'}, "
            f"medications: {', '.join(history.medications) or 'none reported'}, "
            f"past conditions: {', '.join(history.past_conditions) or 'none reported'}."
        )
        state["response"] = summary
        return state

    # Ask next question
    question = INTAKE_QUESTIONS[history.step]

    if state.get("just_started_history"):
        state["response"] = (
            "Thank you. I will collect your health history.\n\n" + question
        )
        state["just_started_history"] = False
    else:
        state["response"] = question

    return state
