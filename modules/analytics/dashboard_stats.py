import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class DashboardStats:

    @staticmethod
    def generate_dashboard(
        users: int,
        sales: float,
        traffic: int,
        orders: int
    ):

        dashboard = {
            "users": users,
            "sales": sales,
            "traffic": traffic,
            "orders": orders,
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info(
            "Dashboard stats generated"
        )

        return dashboard

    @staticmethod
    def health_score(
        uptime: float,
        error_rate: float
    ):

        score = (
            uptime * 100
        ) - (error_rate * 10)

        return {
            "health_score": round(score, 2)
        }

    @staticmethod
    def business_summary(
        revenue: float,
        expenses: float
    ):

        profit = revenue - expenses

        return {
            "revenue": revenue,
            "expenses": expenses,
            "profit": profit
        }