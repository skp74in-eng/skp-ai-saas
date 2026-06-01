class UserActivity:
    async def track_user(self, user_id: str):
        return {
            "user": user_id,
            "tracked": True
        }

user_activity = UserActivity()