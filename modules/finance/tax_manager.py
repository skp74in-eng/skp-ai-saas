import logging

logger = logging.getLogger(__name__)


class TaxManager:

    @staticmethod
    def calculate_income_tax(
        annual_income: float
    ):

        if annual_income <= 250000:
            tax = 0

        elif annual_income <= 500000:
            tax = annual_income * 0.05

        elif annual_income <= 1000000:
            tax = annual_income * 0.2

        else:
            tax = annual_income * 0.3

        return {
            "annual_income": annual_income,
            "tax": tax
        }

    @staticmethod
    def calculate_tds(
        amount: float,
        percent: float
    ):

        tds = (amount * percent) / 100

        return {
            "amount": amount,
            "tds_percent": percent,
            "tds_amount": tds
        }