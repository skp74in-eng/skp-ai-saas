class VoskWakeword:
    async def start(self):
        return {
            "engine": "Vosk",
            "status": "listening"
        }


vosk_wakeword = VoskWakeword()