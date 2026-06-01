class WhatsAppCommands:
    async def send_message(self, contact: str, message: str):
        return {
            "contact": contact,
            "message": message,
            "status": "sent"
        }


whatsapp_commands = WhatsAppCommands()