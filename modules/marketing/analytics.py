import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class MarketingAnalytics:

    @staticmethod
    def calculate_ctr(clicks: int, impressions: int):

        if impressions == 0:
            return 0

        return round((clicks / impressions) * 100, 2)

    @staticmethod
    def calculate_conversion_rate(
        conversions: int,
        clicks: int
    ):

        if clicks == 0:
            return 0

        return round((conversions / clicks) * 100, 2)

    @staticmethod
    def generate_report(campaign: dict):

        report = {
            "campaign_name": campaign["name"],
            "platform": campaign["platform"],
            "ctr": MarketingAnalytics.calculate_ctr(
                campaign["metrics"]["clicks"],
                campaign["metrics"]["impressions"]
            ),
            "conversion_rate": MarketingAnalytics.calculate_conversion_rate(
                campaign["metrics"]["conversions"],
                campaign["metrics"]["clicks"]
            ),
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("Analytics report generated")

        return report