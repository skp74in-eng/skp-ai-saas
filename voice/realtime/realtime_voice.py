from datetime import datetime


class RealtimeVoice:
    async def start(self):
        return {
            "service": "realtime_voice",
            "status": "started",
            "timestamp": datetime.utcnow().isoformat()
        }


realtime_voice = RealtimeVoice()