from apscheduler.schedulers.asyncio import AsyncIOScheduler


scheduler = AsyncIOScheduler()


class SchedulerService:

    @staticmethod
    def start():
        scheduler.start()

    @staticmethod
    def add_job(func, trigger="interval", seconds=60):

        scheduler.add_job(
            func,
            trigger,
            seconds=seconds
        )