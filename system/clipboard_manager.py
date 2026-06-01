class ClipboardManager:
    async def get_text(self):
        return {
            "clipboard": ""
        }

    async def set_text(self, text: str):
        return {
            "status": "updated",
            "text": text
        }


clipboard_manager = ClipboardManager()