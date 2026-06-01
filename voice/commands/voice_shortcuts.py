class VoiceShortcuts:
    async def run_shortcut(self, shortcut: str):
        return {
            "shortcut": shortcut,
            "status": "executed"
        }


voice_shortcuts = VoiceShortcuts()