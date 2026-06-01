class ReminderScheduler:
    async def create_reminder(self, title: str):
        return {
            "title": title,
            "status": "scheduled"
        }

reminder_scheduler = ReminderScheduler()