class EventScheduler:
    async def register_event(self, event_name: str):
        return {
            "event": event_name,
            "status": "registered"
        }

event_scheduler = EventScheduler()