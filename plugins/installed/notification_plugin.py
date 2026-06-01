from datetime import datetime


class NotificationPlugin:
    def __init__(self):
        self.name = "Notification Plugin"

    async def send_notification(self, user: str, message: str):
        return {
            "user": user,
            "message": message,
            "sent_at": datetime.utcnow().isoformat()
        }


plugin = NotificationPlugin()