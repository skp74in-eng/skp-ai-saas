class RealtimeRouter:
    async def route(self, event_type: str):
        return {
            "event": event_type,
            "route": "assigned"
        }


realtime_router = RealtimeRouter()