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
