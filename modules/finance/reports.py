import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class FinanceReports:

    @staticmethod
    def generate_income_report(
        invoices: list
    ):

        total_income = sum(
            invoice["total"]
            for invoice in invoices
        )

        return {
            "report_type": "income",
            "total_income": total_income,
            "generated_at": datetime.utcnow().isoformat()
        }

    @staticmethod
    def generate_expense_report(
        expenses: list
    ):

        total_expenses = sum(
            expense["amount"]
            for expense in expenses
        )

        return {
            "report_type": "expense",
            "total_expenses": total_expenses,
            "generated_at": datetime.utcnow().isoformat()
        }

    @staticmethod
    def cashflow_report(
        income: float,
        expenses: float
    ):

        balance = income - expenses

        return {
            "income": income,
            "expenses": expenses,
            "cashflow": balance
        }