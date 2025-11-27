from src.workflow.state import ChatState
from src.schemas.medical_history import MedicalHistory
from src.utils.validators import extract_age, parse_list_from_text


def extract_data(state: ChatState) -> ChatState:
    """
    For 'history' intent:
    - On the first message, treat it as symptom description and create MedicalHistory.
    - On following messages, map answers to intake fields based on history.step.
    """
    if state.get("intent") != "history":
        return state

    user_text = state.get("cleaned_input", "")
    history = state.get("history")

    # First time: create history and treat message as symptoms
    if history is None:
        history = MedicalHistory()
        history.symptoms = parse_list_from_text(user_text)
        history.step = 0 
        state["history"] = history
        state["just_started_history"] = True
        return state

    # Subsequent answers: fill according to current step
    step = history.step

    if step == 0:
        # Age
        age = extract_age(user_text)
        if age is not None:
            history.age = age

    elif step == 1:
        # Gender
        history.gender = user_text.lower()

    elif step == 2:
        # Duration
        history.duration = user_text

    elif step == 3:
        # Allergies
        history.allergies = parse_list_from_text(user_text)

    elif step == 4:
        # Medications
        history.medications = parse_list_from_text(user_text)

    elif step == 5:
        # Past medical conditions
        history.past_conditions = parse_list_from_text(user_text)

    # Move to next question
    history.step = step + 1
    state["history"] = history
    return state
