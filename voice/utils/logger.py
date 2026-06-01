import datetime


class Logger:
    async def log(self, message: str):
        return {
            "message": message,
            "time": datetime.datetime.utcnow().isoformat()
        }


logger = Logger()