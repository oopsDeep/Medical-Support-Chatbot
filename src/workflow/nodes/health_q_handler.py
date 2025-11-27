from src.workflow.state import ChatState
from src.llm_client import LLMClient
from src.config import SYSTEM_PROMPTS

llm = LLMClient()


def handle_health_q(state: ChatState) -> ChatState:
    user_q = state.get("user_message", "")
    answer = llm.ask(SYSTEM_PROMPTS["health_assistant"], user_q)
    state["response"] = answer
    return state
