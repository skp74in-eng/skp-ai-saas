class NotificationService:

    @staticmethod
    async def send_notification(user_id: str, message: str):

        print(f"[NOTIFICATION] {user_id}: {message}")

        return True