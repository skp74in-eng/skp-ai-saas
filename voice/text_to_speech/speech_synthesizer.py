class SpeechSynthesizer:
    async def synthesize(self, text: str):
        return {
            "input_text": text,
            "status": "speech_synthesized"
        }


speech_synthesizer = SpeechSynthesizer()