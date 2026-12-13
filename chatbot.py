
import os
from dotenv import load_dotenv
from groq import Groq


class Chatbot:
    def __init__(self):
        load_dotenv()

        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY is missing from .env")

        self.client = Groq(api_key=api_key)
        self.model = "openai/gpt-oss-20b"

        self.system_prompt = (
            "You are an expert AI engineering mentor. "
            "Teach concepts with practical examples. "
            "Explain technical topics clearly and accurately."
        )

        self.conversation_history = []

    def get_response(self, user_message):

        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.conversation_history
        ]

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )

        assistant_message = response.choices[0].message.content

        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        return assistant_message
