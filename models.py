
from typing import Literal
from pydantic import BaseModel, Field


# The allowed sentiment labels prevent inconsistent classifications.
Sentiment = Literal["positive", "negative", "neutral", "mixed"]


class AspectSentiment(BaseModel):
    # The product feature, service, or subject being discussed.
    aspect: str

    # Sentiment specifically associated with this aspect.
    sentiment: Sentiment

    # A short explanation of the aspect's sentiment.
    explanation: str

    # Exact supporting words taken from the original input.
    evidence: str


class SentimentResult(BaseModel):
    # Overall sentiment of the complete input.
    overall_sentiment: Sentiment

    # Model-estimated confidence, NOT a calibrated probability.
    confidence: float = Field(ge=0.0, le=1.0)

    # A concise explanation of the overall classification.
    summary: str

    # Individual feature or topic sentiment breakdown.
    aspects: list[AspectSentiment] = Field(default_factory=list)

    # Emotions detected, such as joy, frustration, or disappointment.
    emotions: list[str] = Field(default_factory=list)

    # Whether sarcasm or irony appears to be present.
    sarcasm_detected: bool = False

    # Language detected in the submitted text.
    language: str
