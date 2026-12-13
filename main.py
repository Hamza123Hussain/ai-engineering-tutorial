
from chatbot import Chatbot


def main():
    chatbot = Chatbot()

    print("AI Chatbot is ready!")
    print("Type 'exit' to quit.\n")

    while True:
        user_message = input("You: ")

        if user_message.lower() == "exit":
            print("Goodbye!")
            break

        answer = chatbot.get_response(user_message)
        print(f"\nAI: {answer}\n")


if __name__ == "__main__":
    main()
