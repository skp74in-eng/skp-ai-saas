class AudioEmbedding:
    async def generate_audio_embedding(self, audio_path: str):
        return {
            "audio": audio_path,
            "embedding": [0.6, 0.1, 0.3]
        }


audio_embedding = AudioEmbedding()