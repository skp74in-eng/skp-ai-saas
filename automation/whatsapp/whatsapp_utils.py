class WhatsAppUtils:
    async def ping(self):
        return {
            "service": "whatsapp",
            "healthy": True
        }

whatsapp_utils = WhatsAppUtils()