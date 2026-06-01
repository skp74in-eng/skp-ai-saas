class ChatExporter:
    async def export(self, chat_id: str):
        return {
            "chat_id": chat_id,
            "status": "export_ready"
        }

chat_exporter = ChatExporter()