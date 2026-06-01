class ChatbotPipeline:
    async def reply(self, message: str):
        return {
            "message": message,
            "reply": "Enterprise chatbot response"
        }


chatbot_pipeline = ChatbotPipeline()