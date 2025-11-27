from typing import TypedDict
from src.schemas.medical_history import MedicalHistory


class ChatState(TypedDict, total=False):
    user_message: str
    cleaned_input: str
    intent: str              # "health" or "history"
    response: str
    history: MedicalHistory
    just_started_history: bool
    done: bool
