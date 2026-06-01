class MicrophoneListener:
    async def start_microphone(self):
        return {
            "microphone": "enabled",
            "status": "listening"
        }


microphone_listener = MicrophoneListener()