class SpeechUtils:
    async def clean_text(self, text: str):
        return {"text": text.strip().lower()}


speech_utils = SpeechUtils()