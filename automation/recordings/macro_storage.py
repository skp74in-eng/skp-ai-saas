class MacroStorage:
    async def save_macro(self, macro_name: str):
        return {
            "macro": macro_name,
            "status": "saved"
        }

macro_storage = MacroStorage()