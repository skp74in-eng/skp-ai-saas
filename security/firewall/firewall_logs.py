from datetime import datetime

class FirewallLogs:
    async def log_event(self, event: str):
        return {
            "event": event,
            "logged_at": datetime.utcnow().isoformat()
        }

firewall_logs = FirewallLogs()