
# Import os to access environment variables
import os

# Load environment variables from the .env file
from dotenv import load_dotenv

# Import Groq to communicate with the Groq API
from groq import Groq


class Chatbot:
    # Initialize the chatbot when an object is created
    def __init__(self):

        # Load variables stored inside the .env file
        load_dotenv()

        # Retrieve the Groq API key from environment variables
        api_key = os.getenv("GROQ_API_KEY")

        # Stop execution if the API key is missing
        if not api_key:
            raise ValueError("GROQ_API_KEY is missing from .env")

        # Create a Groq client using our API key
        self.client = Groq(api_key=api_key)

        # Specify which language model our chatbot will use
        self.model = "openai/gpt-oss-20b"

        # Define the system instructions that guide AI behavior
        self.system_prompt = (
            "You are an expert AI engineering mentor. "
            "Teach concepts with practical examples. "
            "Explain technical topics clearly and accurately."
        )

        # Store previous user messages and AI responses
        # This list acts as our temporary conversation memory
        self.conversation_history = []

    # Generate an AI response for a new user message
    def get_response(self, user_message):

        # Add the latest user message to conversation history
        self.conversation_history.append({
            "role": "user",
            "content": user_message
        })

        # Prepare the complete message list for the LLM
        # The system prompt defines behavior, while history provides context
        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.conversation_history
        ]

        # Send the messages to the Groq API and request a response
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages
        )

        # Extract the generated text from the API response
        assistant_message = response.choices[0].message.content

        # Save the AI response so it can be used in future conversations
        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message
        })

        # Return the generated response to the application
        return assistant_message
