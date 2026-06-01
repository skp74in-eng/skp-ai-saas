from datetime import datetime
from backend.plugins.templates.base_plugin import BasePlugin


class ChatbotPluginTemplate(BasePlugin):
    def __init__(self):
        super().__init__(name="Chatbot Plugin")

    async def chat(self, message: str):
        return {
            "message": message,
            "reply": "AI chatbot reply",
            "timestamp": datetime.utcnow().isoformat()
        }


chatbot_plugin_template = ChatbotPluginTemplate()