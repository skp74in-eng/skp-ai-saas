import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AIInsights:

    @staticmethod
    def generate_insight(
        analytics_data: dict
    ):

        insights = []

        if analytics_data.get(
            "sales", 0
        ) > 100000:

            insights.append(
                "High revenue growth detected."
            )

        if analytics_data.get(
            "traffic", 0
        ) < 1000:

            insights.append(
                "Website traffic is low."
            )

        if analytics_data.get(
            "conversion_rate", 0
        ) < 2:

            insights.append(
                "Conversion rate needs optimization."
            )

        result = {
            "insights": insights,
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("AI insights generated")

        return result