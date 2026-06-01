import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class WhatsAppReader:

    def __init__(self):
        self.messages = []

    async def receive_message(
        self,
        sender: str,
        message: str
    ):

        data = {
            "sender": sender,
            "message": message,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.messages.append(data)

        logger.info(f"Message received from {sender}")

        return data

    async def get_messages(self):

        return self.messages

    async def clear_messages(self):

        self.messages.clear()

        return {
            "success": True
        }