class AccessLogs:
    async def log_access(self, user_id: str):
        return {
            "user": user_id,
            "logged": True
        }

access_logs = AccessLogs()