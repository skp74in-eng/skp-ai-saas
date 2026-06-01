from twilio.rest import Client
from core.config import settings


class WhatsAppService:

    client = Client(
        settings.TWILIO_SID,
        settings.TWILIO_AUTH_TOKEN
    )

    @staticmethod
    def send_message(to: str, message: str):

        response = WhatsAppService.client.messages.create(
            body=message,
            from_=settings.TWILIO_WHATSAPP_NUMBER,
            to=f"whatsapp:{to}"
        )

        return response.sid