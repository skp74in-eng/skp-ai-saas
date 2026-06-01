class MouseEvents:
    async def create_event(self, event_name: str):
        return {
            "event": event_name,
            "status": "created"
        }

mouse_events = MouseEvents()