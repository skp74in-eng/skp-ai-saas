class EdgeTTSEngine:
    async def synthesize(self, text: str):
        return {
            "engine": "Edge TTS",
            "text": text,
            "audio": "edge_audio_output.mp3"
        }


edge_tts_engine = EdgeTTSEngine()