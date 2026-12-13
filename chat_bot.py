
# Import os so we can read environment variables.
import os

# Import load_dotenv to load settings from our .env file.
from dotenv import load_dotenv

# Import Groq's official Python client.
from groq import Groq


# Load environment variables from the .env file.
load_dotenv()


# Read our Groq API key from the environment.
api_key = os.getenv("GROQ_API_KEY")


# Check that an API key exists before creating the client.
if not api_key:
    raise ValueError(
        "GROQ_API_KEY is missing. Please configure your .env file."
    )


# Create a client that will communicate with Groq.
client = Groq(api_key=api_key)


def main():
    # This is the message we want to send to the AI.
    user_message = "Explain what an AI Engineer does in simple terms."

    # Send a request to Groq's Chat Completions API.
    response = client.chat.completions.create(
        # The model that will generate our response.
        model="openai/gpt-oss-20b",

        # Messages provide the context for the model.
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful AI assistant. "
                    "Explain concepts clearly and simply."
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    )

    # Extract the assistant's response from the API result.
    assistant_message = response.choices[0].message.content

    # Display the original question and AI response.
    print(f"\nYou: {user_message}")
    print(f"\nAssistant: {assistant_message}")


# Run main() only when this file is executed directly.
if __name__ == "__main__":
    main()
