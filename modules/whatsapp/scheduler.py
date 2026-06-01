from apscheduler.schedulers.asyncio import AsyncIOScheduler
from modules.whatsapp.sender import WhatsAppSender
import logging

logger = logging.getLogger(__name__)


class WhatsAppScheduler:

    def __init__(self):

        self.scheduler = AsyncIOScheduler()
        self.sender = WhatsAppSender()

    def start(self):

        self.scheduler.start()

        logger.info("WhatsApp Scheduler Started")

    def stop(self):

        self.scheduler.shutdown()

        logger.info("WhatsApp Scheduler Stopped")

    def schedule_message(
        self,
        phone: str,
        message: str,
        run_date
    ):

        self.scheduler.add_job(
            self.sender.send_text,
            trigger="date",
            run_date=run_date,
            args=[phone, message]
        )

        return {
            "success": True,
            "scheduled_for": str(run_date)
        }