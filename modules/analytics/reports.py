import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AnalyticsReports:

    @staticmethod
    def generate_sales_report(
        sales_data: list
    ):

        total_sales = sum(
            item["amount"]
            for item in sales_data
        )

        report = {
            "report_type": "sales",
            "total_sales": total_sales,
            "records": len(sales_data),
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("Sales report generated")

        return report

    @staticmethod
    def generate_user_report(
        users: list
    ):

        report = {
            "total_users": len(users),
            "active_users": len([
                user for user in users
                if user.get("active")
            ]),
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("User report generated")

        return report

    @staticmethod
    def performance_report(
        metrics: list
    ):

        average = sum(metrics) / len(metrics) \
            if metrics else 0

        return {
            "average_performance": average,
            "samples": len(metrics)
        }