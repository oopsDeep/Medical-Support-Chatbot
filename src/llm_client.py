import os
from dotenv import load_dotenv
from groq import Groq
from src.config import GROQ_MODEL

load_dotenv()


class LLMClient:
    def __init__(self, model: str = GROQ_MODEL):
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY missing in .env")

        self.client = Groq(api_key=api_key)
        self.model = model

    def ask(self, system_prompt: str, user_message: str) -> str:
        """Send a prompt to the LLM and return the response text."""
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_message},
                ],
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"LLM Error: {e}"
