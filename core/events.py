from core.logger import log_info


async def startup_event():

    log_info("SKP-AI Enterprise Server Started")


async def shutdown_event():

    log_info("SKP-AI Enterprise Server Stopped")
