import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class SupportChatBot:

    def __init__(self):

        self.responses = {
            "hello": "Hello 👋 Welcome to SKP AI Support.",
            "pricing": "Please check our pricing section.",
            "refund": "Refund requests are processed within 7 days.",
            "support": "Our support team will contact you shortly."
        }

    def get_response(
        self,
        message: str
    ):

        message = message.lower()

        for keyword, response in self.responses.items():

            if keyword in message:

                logger.info(
                    f"Auto response triggered for {keyword}"
                )

                return {
                    "response": response,
                    "timestamp": datetime.utcnow().isoformat()
                }

        return {
            "response": "Sorry, I could not understand your request.",
            "timestamp": datetime.utcnow().isoformat()
        }