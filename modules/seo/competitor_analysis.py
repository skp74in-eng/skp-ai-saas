import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CompetitorAnalysis:

    def __init__(self):

        self.competitors = []

    def add_competitor(
        self,
        name: str,
        domain: str,
        traffic: int
    ):

        competitor = {
            "name": name,
            "domain": domain,
            "traffic": traffic,
            "added_at": datetime.utcnow().isoformat()
        }

        self.competitors.append(competitor)

        logger.info(
            f"Competitor added: {name}"
        )

        return competitor

    def compare_traffic(self):

        return sorted(
            self.competitors,
            key=lambda x: x["traffic"],
            reverse=True
        )

    def top_competitor(self):

        if not self.competitors:
            return None

        return max(
            self.competitors,
            key=lambda x: x["traffic"]
        )