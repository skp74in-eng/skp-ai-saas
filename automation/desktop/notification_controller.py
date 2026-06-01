class NotificationController:
    async def notify(self, title: str, message: str):
        return {
            "title": title,
            "status": "queued"
        }

notification_controller = NotificationController()