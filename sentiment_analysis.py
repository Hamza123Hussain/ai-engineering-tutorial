import dotenv
import os
from openai import OpenAI

dotenv.load_dotenv()


class Analyzer:

    def __init__(self):
        self.llm= os.getenv("Groq_API_KEY")
        base_url="https://api.groq.com/openai/v1"

        self.messages=[
            {"role":"system",
            "content":"Classify the sentiment of the following text as positive, negative, or neutral. Provide a brief explanation for your classification."
            }
        ]

    def sentiment_analysis(self,text):
        pass    


def main():
    pass


if __name__ == "__main__":
    main()