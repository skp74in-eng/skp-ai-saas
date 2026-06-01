class KeyboardUtils:
    async def health_check(self):
        return {
            "keyboard": "healthy"
        }

keyboard_utils = KeyboardUtils()