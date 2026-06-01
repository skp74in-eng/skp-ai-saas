from datetime import datetime
from typing import Dict, Any

from .keyword_analyzer import KeywordAnalyzer
from .backlink_tracker import BacklinkTracker
from .traffic_analyzer import TrafficAnalyzer


class SEOReport:

    def __init__(self):
        self.keyword_analyzer = KeywordAnalyzer()
        self.backlink_tracker = BacklinkTracker()
        self.traffic_analyzer = TrafficAnalyzer()

    def generate_report(self, data: Dict[str, Any]) -> Dict[str, Any]:

        keyword_report = self.keyword_analyzer.analyze(
            data.get("keywords", [])
        )

        backlink_report = self.backlink_tracker.analyze(
            data.get("backlinks", [])
        )

        traffic_report = self.traffic_analyzer.analyze(
            data.get("traffic", {})
        )

        seo_score = self._calculate_seo_score(
            keyword_report,
            backlink_report,
            traffic_report
        )

        return {
            "generated_at": datetime.utcnow().isoformat(),
            "seo_score": seo_score,
            "keywords": keyword_report,
            "backlinks": backlink_report,
            "traffic": traffic_report
        }

    def _calculate_seo_score(
        self,
        keyword_data,
        backlink_data,
        traffic_data
    ):

        score = 0

        score += min(
            keyword_data["ranking_keywords"] * 2,
            40
        )

        score += min(
            backlink_data["quality_backlinks"] * 1.5,
            30
        )

        score += min(
            traffic_data["organic_visitors"] / 100,
            30
        )

        return round(min(score, 100), 2)