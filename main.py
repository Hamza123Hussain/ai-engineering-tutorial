
# ---------------------------------------------------------
# STEP 1: IMPORT REQUIRED MODULES
# ---------------------------------------------------------

# Import Python's built-in JSON module.
#
# We use it to convert Python dictionaries into
# nicely formatted JSON strings for terminal output.
import json


# Import the Analyzer class from analyzer.py.
#
# This connects main.py to our AI processing engine.
#
# We do not need to initialize the Groq client here.
# Analyzer handles that internally.
from analyzer import Analyzer


# ---------------------------------------------------------
# STEP 2: DEFINE THE APPLICATION ENTRY FUNCTION
# ---------------------------------------------------------

# main() is the central function that controls
# the execution of our application.
#
# It coordinates the input, analysis, and output.
def main():


    # -----------------------------------------------------
    # STEP 2A: INITIALIZE THE ANALYZER
    # -----------------------------------------------------

    # Create an instance of the Analyzer class.
    #
    # This automatically calls Analyzer.__init__()
    # from analyzer.py.
    #
    # During initialization:
    # 1. The API key is loaded.
    # 2. The API key is checked.
    # 3. The Groq client is created.
    # 4. The configured model name is stored.
    analyzer = Analyzer()


    # -----------------------------------------------------
    # STEP 2B: DEFINE THE INPUT TEXT
    # -----------------------------------------------------

    # This is the customer review we want to analyze.
    #
    # Triple quotes allow us to write multiline strings.
    #
    # In a real application, this input might come from:
    # - A user submitting a form.
    # - A customer review database.
    # - An uploaded CSV file.
    # - A REST API request.
    review = """
    I absolutely love the design and performance of this laptop.
    The battery life is excellent, but the keyboard feels cheap
    and the price is much higher than I expected.
    """


    # -----------------------------------------------------
    # STEP 2C: CALL THE AI ANALYSIS FUNCTION
    # -----------------------------------------------------

    # Pass the review to sentiment_analysis().
    #
    # This function exists inside analyzer.py.
    #
    # The execution now moves into analyzer.py:
    #
    # 1. Input validation.
    # 2. Prompt construction.
    # 3. API request to Groq.
    # 4. LLM response extraction.
    # 5. Pydantic validation using models.py.
    # 6. Evidence validation.
    #
    # After successful processing, the validated
    # SentimentResult object is returned here.
    result = analyzer.sentiment_analysis(review)


    # -----------------------------------------------------
    # STEP 2D: CONVERT PYDANTIC OBJECT INTO A DICTIONARY
    # -----------------------------------------------------

    # result is a Pydantic SentimentResult object.
    #
    # model_dump() converts it into a normal Python dictionary.
    #
    # This makes it convenient to serialize the result
    # using Python's built-in JSON library.
    output = result.model_dump()


    # -----------------------------------------------------
    # STEP 2E: DISPLAY THE FINAL RESULT
    # -----------------------------------------------------

    # json.dumps() converts the Python dictionary
    # into a JSON-formatted string.
    #
    # indent=4:
    # Adds indentation to make the output readable.
    #
    # ensure_ascii=False:
    # Preserves non-English characters instead of
    # converting them into escaped Unicode sequences.
    #
    # print():
    # Displays the final result in the terminal.
    print(
        json.dumps(
            output,
            indent=4,
            ensure_ascii=False
        )
    )


# ---------------------------------------------------------
# STEP 3: PYTHON APPLICATION ENTRY POINT
# ---------------------------------------------------------

# __name__ is a special Python variable.
#
# When we execute:
#     python main.py
#
# Python sets __name__ to "__main__".
#
# Therefore, main() executes.
#
# If another Python file imports main.py,
# main() will not automatically execute.
#
# This makes the file reusable and prevents
# unwanted execution during imports.
if __name__ == "__main__":

    # Start the application.
    main()
