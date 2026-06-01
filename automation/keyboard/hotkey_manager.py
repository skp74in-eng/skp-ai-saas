class HotkeyManager:
    async def register_hotkey(self, name: str):
        return {
            "hotkey": name,
            "status": "registered"
        }

hotkey_manager = HotkeyManager()