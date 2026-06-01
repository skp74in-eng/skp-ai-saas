from apscheduler.schedulers.background import BackgroundScheduler
from core.logger import logger

scheduler = BackgroundScheduler()


def start_scheduler():
    scheduler.start()
    logger.info("Scheduler Started")