from datetime import datetime


class EmailSender:
    async def send_email(
        self,
        recipient: str,
        subject: str,
        body: str
    ):
        return {
            "recipient": recipient,
            "subject": subject,
            "status": "queued",
            "timestamp": datetime.utcnow().isoformat()
        }


email_sender = EmailSender()