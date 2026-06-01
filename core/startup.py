from core.logger import logger
from core.scheduler import start_scheduler


async def initialize_system():
    logger.info("Initializing SKP-AI Enterprise System")

    start_scheduler()

    logger.info("System Ready")