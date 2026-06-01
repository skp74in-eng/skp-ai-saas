class TranscriptFormatter:
    async def format(self, transcript: str):
        formatted = transcript.strip().capitalize()

        return {
            "formatted_transcript": formatted
        }


transcript_formatter = TranscriptFormatter()