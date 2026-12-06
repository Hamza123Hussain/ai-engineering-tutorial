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
        response= self.llm.chat.completions.create(
        model="openai/gpt-oss-20b",
        temperature=0.1,
        messages=[
            *self.messages,
            {"role":"user","content":text}
        ]
        )   
        return response.choices[0].message.content


def main():
    analyzer=Analyzer()
    result=analyzer.sentiment_analysis("I love this product! It has exceeded my expectations.")
    print(result)


if __name__ == "__main__":
    main()