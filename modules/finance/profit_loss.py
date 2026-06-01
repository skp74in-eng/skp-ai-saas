import logging

logger = logging.getLogger(__name__)


class ProfitLossManager:

    @staticmethod
    def calculate_profit(
        revenue: float,
        expenses: float
    ):

        profit = revenue - expenses

        return {
            "revenue": revenue,
            "expenses": expenses,
            "profit": profit
        }

    @staticmethod
    def calculate_loss(
        revenue: float,
        expenses: float
    ):

        loss = expenses - revenue

        return {
            "revenue": revenue,
            "expenses": expenses,
            "loss": loss if loss > 0 else 0
        }

    @staticmethod
    def profit_margin(
        revenue: float,
        profit: float
    ):

        if revenue == 0:
            return 0

        return round((profit / revenue) * 100, 2)