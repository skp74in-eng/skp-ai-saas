class AudioQueue:
    def __init__(self):
        self.queue = []

    async def add(self, audio: str):
        self.queue.append(audio)

        return {
            "queue_size": len(self.queue),
            "status": "audio_added"
        }


audio_queue = AudioQueue()