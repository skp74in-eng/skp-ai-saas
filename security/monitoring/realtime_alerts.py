class RealtimeAlerts:
    async def send_alert(self, message: str):
        return {
            "alert": message,
            "sent": True
        }

realtime_alerts = RealtimeAlerts()