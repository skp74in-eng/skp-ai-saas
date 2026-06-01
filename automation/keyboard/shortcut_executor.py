class ShortcutExecutor:
    async def execute(self, shortcut: str):
        return {
            "shortcut": shortcut,
            "status": "executed"
        }

shortcut_executor = ShortcutExecutor()