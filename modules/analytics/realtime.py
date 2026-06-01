import time
import random
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class RealTimeAnalytics:

    def __init__(self):

        self.live_data = []

    def generate_live_metric(
        self,
        metric_name: str
    ):

        metric = {
            "metric": metric_name,
            "value": random.randint(1, 1000),
            "timestamp": datetime.utcnow().isoformat()
        }

        self.live_data.append(metric)

        logger.info(
            f"Realtime metric generated: {metric_name}"
        )

        return metric

    def stream_metrics(
        self,
        metric_name: str,
        interval: int = 1,
        iterations: int = 5
    ):

        results = []

        for _ in range(iterations):

            metric = self.generate_live_metric(
                metric_name
            )

            results.append(metric)

            time.sleep(interval)

        return results

    def get_live_data(self):

        return self.live_data