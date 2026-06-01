from datetime import datetime


class ConversationMemory:
    def __init__(self):
        self.messages = []

    async def save_message(self, message: str):
        self.messages.append(message)

        return {
            "message": message,
            "status": "saved",
            "timestamp": datetime.utcnow().isoformat()
        }


conversation_memory = ConversationMemory()