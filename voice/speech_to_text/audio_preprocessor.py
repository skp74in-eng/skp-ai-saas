class AudioPreprocessor:
    async def preprocess(self, audio_path: str):
        return {
            "audio": audio_path,
            "status": "preprocessed"
        }


audio_preprocessor = AudioPreprocessor()