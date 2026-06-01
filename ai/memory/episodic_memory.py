from datetime import datetime


class EpisodicMemory:
    def __init__(self):
        self.events = []

    async def remember_event(self, event: str):
        self.events.append(event)

        return {
            "event": event,
            "status": "remembered",
            "timestamp": datetime.utcnow().isoformat()
        }


episodic_memory = EpisodicMemory()