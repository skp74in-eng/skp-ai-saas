import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class RankingTracker:

    def __init__(self):

        self.rankings = []

    def add_ranking(
        self,
        keyword: str,
        position: int,
        search_engine: str = "Google"
    ):

        ranking = {
            "keyword": keyword,
            "position": position,
            "search_engine": search_engine,
            "tracked_at": datetime.utcnow().isoformat()
        }

        self.rankings.append(ranking)

        logger.info(
            f"Ranking added for {keyword}"
        )

        return ranking

    def get_rankings(self):

        return self.rankings

    def top_keywords(self):

        return sorted(
            self.rankings,
            key=lambda x: x["position"]
        )[:10]