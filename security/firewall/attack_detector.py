class AttackDetector:
    async def detect(self):
        return {
            "threat_detected": False
        }

attack_detector = AttackDetector()