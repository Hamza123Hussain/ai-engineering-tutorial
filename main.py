
import json

from analyzer import Analyzer


def main():
    # Initialize the analyzer once.
    analyzer = Analyzer()

    # Example customer review.
    review = """
    I absolutely love the design and performance of this laptop.
    The battery life is excellent, but the keyboard feels cheap
    and the price is much higher than I expected.
    """

    try:
        # Send the review to our sentiment analysis pipeline.
        result = analyzer.sentiment_analysis(review)

        # Convert the validated Pydantic object into a dictionary.
        output = result.model_dump()

        # Pretty-print the structured analysis.
        print(json.dumps(output, indent=4, ensure_ascii=False))

    except (ValueError, RuntimeError) as error:
        # Display a useful error without crashing unexpectedly.
        print(f"Analysis error: {error}")


if __name__ == "__main__":
    main()
