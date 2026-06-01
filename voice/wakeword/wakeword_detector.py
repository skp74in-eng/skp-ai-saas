class WakewordDetector:
    async def detect(self, text: str):
        detected = "skp" in text.lower()

        return {
            "input": text,
            "wakeword_detected": detected
        }


wakeword_detector = WakewordDetector()