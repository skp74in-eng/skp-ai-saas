from datetime import datetime


class AnalyticsService:

    @staticmethod
    def log_event(event_name: str, metadata: dict = None):

        log = {
            "event": event_name,
            "metadata": metadata or {},
            "timestamp": datetime.utcnow().isoformat()
        }

        print(log)

        return log