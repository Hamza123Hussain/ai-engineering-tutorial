
# Import Literal from Python's typing module.
# Literal allows us to restrict a variable to specific values.
#
# For example, our sentiment must be one of:
# positive, negative, neutral, or mixed.
#
# This prevents inconsistent sentiment labels.
from typing import Literal


# Import BaseModel and Field from Pydantic.
#
# BaseModel:
# Provides a convenient way to define structured data models
# and automatically validate their fields.
#
# Field:
# Allows us to add additional validation rules,
# such as minimum and maximum numerical values.
from pydantic import BaseModel, Field


# ---------------------------------------------------------
# STEP 1: DEFINE ALLOWED SENTIMENT CATEGORIES
# ---------------------------------------------------------

# Create a reusable type called Sentiment.
#
# Whenever we use this type, the value must match
# one of the four allowed sentiment categories.
#
# Examples:
# "positive" = Valid
# "negative" = Valid
# "angry"    = Invalid
#
# We use this type in multiple classes so that
# sentiment classification remains consistent.
Sentiment = Literal[
    "positive",
    "negative",
    "neutral",
    "mixed"
]


# ---------------------------------------------------------
# STEP 2: DEFINE THE ASPECT SENTIMENT MODEL
# ---------------------------------------------------------

# An aspect is an individual feature, topic, or component
# mentioned in the user's text.
#
# Example input:
# "The camera is excellent, but the battery is terrible."
#
# The AI should identify two aspects:
# 1. Camera -> Positive
# 2. Battery -> Negative
#
# This class defines the structure of ONE aspect.
#
# BaseModel makes Pydantic validate the data
# whenever we create an AspectSentiment object.
class AspectSentiment(BaseModel):

    # The name of the feature or subject being analyzed.
    #
    # Example: "Camera", "Battery", "Customer Service".
    aspect: str

    # The sentiment associated with this specific aspect.
    #
    # We use our previously defined Sentiment type,
    # meaning only the four allowed categories are accepted.
    sentiment: Sentiment

    # A short explanation describing why the AI
    # assigned this sentiment to the aspect.
    #
    # Example: "The customer expresses satisfaction
    # with the camera quality."
    explanation: str

    # Supporting evidence copied from the original input.
    #
    # Example:
    # Original text: "The camera is excellent."
    # Evidence: "camera is excellent"
    #
    # This helps us trace the classification back
    # to the actual words supplied by the user.
    evidence: str


# ---------------------------------------------------------
# STEP 3: DEFINE THE COMPLETE SENTIMENT RESULT
# ---------------------------------------------------------

# This class represents the COMPLETE sentiment analysis.
#
# Unlike AspectSentiment, which represents one feature,
# SentimentResult contains the overall analysis,
# including multiple individual aspects.
#
# This is our main output schema.
class SentimentResult(BaseModel):

    # Overall sentiment of the complete text.
    #
    # Example:
    # "The camera is excellent, but the battery is terrible."
    # Overall sentiment -> mixed.
    overall_sentiment: Sentiment

    # Model-estimated confidence score.
    #
    # Field(ge=0.0, le=1.0) means:
    # ge = Greater than or equal to 0.0
    # le = Less than or equal to 1.0
    #
    # Therefore, values outside the range are rejected.
    #
    # IMPORTANT:
    # This is an LLM estimate, not a statistically
    # calibrated probability of correctness.
    confidence: float = Field(
        ge=0.0,
        le=1.0
    )

    # A short natural-language explanation
    # of the overall sentiment classification.
    summary: str

    # A list containing individual aspect analyses.
    #
    # Each item in this list must follow the
    # AspectSentiment model defined above.
    #
    # default_factory=list creates a fresh empty list
    # if the AI does not return any aspects.
    aspects: list[AspectSentiment] = Field(
        default_factory=list
    )

    # A list of emotions detected in the text.
    #
    # Examples:
    # ["happiness", "frustration", "disappointment"]
    #
    # An empty list is allowed when no clear emotions
    # can be identified.
    emotions: list[str] = Field(
        default_factory=list
    )

    # Indicates whether sarcasm or irony was detected.
    #
    # bool means the value must be True or False.
    #
    # False is the default if the field is omitted.
    sarcasm_detected: bool = False

    # Language detected in the original text.
    #
    # Examples:
    # "English", "Urdu", "Spanish".
    language: str


# ---------------------------------------------------------
# HOW THIS FILE IS USED
# ---------------------------------------------------------

# analyzer.py imports SentimentResult.
#
# After receiving JSON from the Groq API,
# analyzer.py passes that JSON into:
#
# SentimentResult.model_validate_json(content)
#
# Pydantic then checks whether the returned data
# matches the structure and validation rules above.
#
# If valid:
#     A SentimentResult Python object is returned.
#
# If invalid:
#     Pydantic raises a ValidationError.
