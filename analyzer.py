
import os
from openai import OpenAI, OpenAIError
from dotenv import load_dotenv
from pydantic import ValidationError

from models import SentimentResult


# Load environment variables from the .env file.
load_dotenv()


# Keep the prompt separate from the application logic.
SYSTEM_PROMPT = """
You are an advanced sentiment analysis engine.

Analyze the user's text carefully and return valid JSON.

Classification rules:
1. positive: Clearly favorable opinions or experiences.
2. negative: Clearly unfavorable opinions or experiences.
3. neutral: Factual text without a clear positive or negative opinion.
4. mixed: Both positive and negative opinions are expressed.

Analysis requirements:
- Identify the overall sentiment.
- Estimate confidence between 0 and 1.
- Explain the classification briefly.
- Identify relevant aspects and their individual sentiments.
- Include exact supporting evidence copied from the input.
- Detect emotions where reasonably supported.
- Detect sarcasm only when there are meaningful indicators.
- Identify the language of the input.
- Do not invent aspects, emotions, or evidence.
- Do not treat a lack of information as negative sentiment.
- Return JSON only, with no Markdown or additional commentary.

Required JSON fields:
overall_sentiment, confidence, summary, aspects,
emotions, sarcasm_detected, language.

Each aspect must contain:
aspect, sentiment, explanation, evidence.
"""


class Analyzer:

    def __init__(self):
        # Read credentials securely instead of hardcoding API keys.
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError(
                "GROQ_API_KEY is missing. Check your .env file."
            )

        # Groq provides an OpenAI-compatible API endpoint.
        self.llm = OpenAI(
            api_key=api_key,
            base_url="https://api.groq.com/openai/v1",
            timeout=30.0,
            max_retries=2
        )

        # Allow the model to be changed without editing source code.
        self.model = os.getenv(
            "GROQ_MODEL", "openai/gpt-oss-20b"
        )

    def sentiment_analysis(self, text: str) -> SentimentResult:
        # Validate input before making an API request.
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Input text must be a non-empty string.")

        try:
            # Ask the model for JSON rather than free-form text.
            response = self.llm.chat.completions.create(
                model=self.model,
                temperature=0,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": text.strip()}
                ]
            )

            # Extract the model's response safely.
            content = response.choices[0].message.content

            if not content:
                raise ValueError("The model returned an empty response.")

            # Parse and validate every field against our schema.
            result = SentimentResult.model_validate_json(content)

            # Ensure evidence actually exists in the original input.
            for aspect in result.aspects:
                if aspect.evidence not in text:
                    raise ValueError(
                        f"Evidence was not found in input: {aspect.evidence}"
                    )

            return result

        except (OpenAIError, ValidationError, ValueError) as error:
            # Preserve the original error for debugging and callers.
            raise RuntimeError(
                f"Sentiment analysis failed: {error}"
            ) from error
