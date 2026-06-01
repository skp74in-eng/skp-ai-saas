from twilio.rest import Client
from core.config import settings
import logging

logger = logging.getLogger(__name__)


class WhatsAppSender:

    def __init__(self):
        self.client = Client(
            settings.TWILIO_SID,
            settings.TWILIO_AUTH_TOKEN
        )

    async def send_text(
        self,
        to: str,
        message: str
    ):

        try:

            response = self.client.messages.create(
                body=message,
                from_=settings.TWILIO_WHATSAPP_NUMBER,
                to=f"whatsapp:{to}"
            )

            logger.info(f"WhatsApp message sent: {response.sid}")

            return {
                "success": True,
                "sid": response.sid
            }

        except Exception as e:

            logger.error(str(e))

            return {
                "success": False,
                "error": str(e)
            }