class AutoReply:
    async def generate_reply(self, text: str):
        return {
            "input": text,
            "reply": "Auto reply generated"
        }

auto_reply = AutoReply()