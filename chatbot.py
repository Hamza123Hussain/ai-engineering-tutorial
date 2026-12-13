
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
            "You are a helpful AI assistant. "
            "Provide accurate, clear and useful answers."
        )

    def get_response(self, user_message):
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self.system_prompt},
                {"role": "user", "content": user_message}
            ]
        )

        return response.choices[0].message.content
