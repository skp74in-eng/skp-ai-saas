import smtplib
import logging
from email.mime.text import MIMEText
from datetime import datetime

logger = logging.getLogger(__name__)


class EmailMarketing:

    def __init__(
        self,
        smtp_host,
        smtp_port,
        smtp_user,
        smtp_password
    ):

        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.smtp_user = smtp_user
        self.smtp_password = smtp_password

    def send_campaign(
        self,
        recipients: list,
        subject: str,
        content: str
    ):

        success = []

        for email in recipients:

            try:

                msg = MIMEText(content)

                msg["Subject"] = subject
                msg["From"] = self.smtp_user
                msg["To"] = email

                with smtplib.SMTP(
                    self.smtp_host,
                    self.smtp_port
                ) as server:

                    server.starttls()

                    server.login(
                        self.smtp_user,
                        self.smtp_password
                    )

                    server.send_message(msg)

                success.append(email)

                logger.info(f"Email sent to {email}")

            except Exception as e:

                logger.error(str(e))

        return {
            "success_count": len(success),
            "sent_to": success,
            "timestamp": datetime.utcnow().isoformat()
        }