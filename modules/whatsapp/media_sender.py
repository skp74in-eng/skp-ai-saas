from twilio.rest import Client
from core.config import settings
import logging

logger = logging.getLogger(__name__)


class WhatsAppMediaSender:

    def __init__(self):

        self.client = Client(
            settings.TWILIO_SID,
            settings.TWILIO_AUTH_TOKEN
        )

    async def send_media(
        self,
        to: str,
        media_url: str,
        caption: str = ""
    ):

        try:

            response = self.client.messages.create(
                body=caption,
                media_url=[media_url],
                from_=settings.TWILIO_WHATSAPP_NUMBER,
                to=f"whatsapp:{to}"
            )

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