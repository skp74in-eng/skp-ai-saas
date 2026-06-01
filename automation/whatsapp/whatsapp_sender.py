class WhatsAppSender:
    async def send(self, recipient: str, message: str):
        return {
            "recipient": recipient,
            "status": "queued"
        }

whatsapp_sender = WhatsAppSender()