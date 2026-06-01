from datetime import datetime


class PluginEvents:
    async def emit_event(self, event_name: str):
        return {
            "event": event_name,
            "emitted_at": datetime.utcnow().isoformat()
        }


plugin_events = PluginEvents()