"""
OPEN MIND AI - Main Application
Version 0.1.0
"""

from ai.chat import ChatSession
from ai.security import validate_message
from ai.config import PROJECT_NAME, VERSION, DEFAULT_MODE


def start():
    chat = ChatSession()
    chat.mode = DEFAULT_MODE

    print("=" * 40)
    print(PROJECT_NAME)
    print("Version:", VERSION)
    print("Mode:", DEFAULT_MODE)
    print("Type 'exit' to quit.")
    print("=" * 40)

    while True:
        message = input("You: ")

        if message.lower().strip() == "exit":
            print("Goodbye!")
            break

        valid, result = validate_message(message)

        if not valid:
            print("Security:", result)
            continue

        print("AI:", chat.send_message(result))


if __name__ == "__main__":
    start()
