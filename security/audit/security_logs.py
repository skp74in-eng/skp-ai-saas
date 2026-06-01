class SecurityLogs:
    async def log_security_event(self, event: str):
        return {
            "event": event,
            "type": "security"
        }

security_logs = SecurityLogs()