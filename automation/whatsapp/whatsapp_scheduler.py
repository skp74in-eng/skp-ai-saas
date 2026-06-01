class WhatsAppScheduler:
    async def schedule(self, task_name: str):
        return {
            "task": task_name,
            "status": "scheduled"
        }

whatsapp_scheduler = WhatsAppScheduler()