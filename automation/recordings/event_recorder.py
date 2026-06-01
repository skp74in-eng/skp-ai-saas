class EventRecorder:
    async def record_event(self, event_name: str):
        return {
            "event": event_name,
            "status": "recorded"
        }

event_recorder = EventRecorder()