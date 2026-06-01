import logging

logger = logging.getLogger(__name__)


class WhatsAppAutoReply:

    def __init__(self):

        self.rules = {
            "hello": "Hello 👋 How can I help you?",
            "hi": "Hi 😊 Welcome to SKP AI.",
            "price": "Please visit our pricing page.",
            "support": "Support team will contact you shortly."
        }

    async def generate_reply(self, message: str):

        lower = message.lower()

        for keyword, reply in self.rules.items():

            if keyword in lower:
                return reply

        return "I am SKP AI Bot 🤖"