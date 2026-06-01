from datetime import datetime


class EmailScheduler:
    async def schedule_email(
        self,
        recipient: str,
        send_time: str
    ):
        return {
            "recipient": recipient,
            "send_time": send_time,
            "scheduled_at": datetime.utcnow().isoformat()
        }


email_scheduler = EmailScheduler()