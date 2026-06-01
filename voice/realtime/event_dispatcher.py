class EventDispatcher:
    async def dispatch(self, event: str):
        return {
            "event": event,
            "status": "dispatched"
        }


event_dispatcher = EventDispatcher()