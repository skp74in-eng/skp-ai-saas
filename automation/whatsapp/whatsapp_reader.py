class WhatsAppReader:
    async def fetch_messages(self):
        return {
            "messages": [],
            "status": "fetched"
        }

whatsapp_reader = WhatsAppReader()