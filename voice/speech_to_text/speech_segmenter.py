class SpeechSegmenter:
    async def segment(self, audio: str):
        return {
            "audio": audio,
            "segments": ["segment_1", "segment_2"]
        }


speech_segmenter = SpeechSegmenter()