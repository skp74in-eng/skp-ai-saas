class WhatsAppWeb:
    async def health_check(self):
        return {
            "service": "whatsapp_web",
            "status": "online"
        }

whatsapp_web = WhatsAppWeb()