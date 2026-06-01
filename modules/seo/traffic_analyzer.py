import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class TrafficAnalyzer:

    def __init__(self):

        self.records = []

    def add_traffic_record(
        self,
        source: str,
        visitors: int
    ):

        record = {
            "source": source,
            "visitors": visitors,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.records.append(record)

        logger.info(
            f"Traffic record added for {source}"
        )

        return record

    def total_visitors(self):

        return sum(
            record["visitors"]
            for record in self.records
        )

    def top_sources(self):

        return sorted(
            self.records,
            key=lambda x: x["visitors"],
            reverse=True
        )

    def analytics_summary(self):

        return {
            "total_sources": len(self.records),
            "total_visitors": self.total_visitors(),
            "top_sources": self.top_sources()[:5]
        }