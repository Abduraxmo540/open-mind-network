"""
OPEN MIND AI - Chat System
Version 0.1.0
"""

class ChatSession:

    def __init__(self):
        self.history = []
        self.mode = "offline"

    def send_message(self, message):
        message = message.strip()

        if not message:
            return "Iltimos, xabar yozing."

        self.history.append({
            "role": "user",
            "content": message
        })

        response = (
            "OPEN MIND AI xabaringizni qabul qildi. "
            "AI modeli hali ulanmagan."
        )

        self.history.append({
            "role": "assistant",
            "content": response
        })

        return response

    def get_history(self):
        return self.history


if __name__ == "__main__":
    chat = ChatSession()

    print("OPEN MIND AI V0.1")
    print("Chiqish uchun: exit")

    while True:
        user_message = input("Siz: ")

        if user_message.lower() == "exit":
            print("OPEN MIND AI: Xayr!")
            break

        print("AI:", chat.send_message(user_messag
      e))
