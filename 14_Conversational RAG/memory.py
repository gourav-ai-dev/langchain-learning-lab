class ChatMemory:
    def __init__(self):
        self.history = []

    def add(self, user, ai):
        self.history.append({
            "user": user,
            "ai": ai
        })

    def get_history(self):
        chat_text = ""
        for chat in self.history:
            chat_text += f"User: {chat['user']}\n"
            chat_text += f"AI: {chat['ai']}\n"
        return chat_text