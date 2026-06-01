import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ExpenseManager:

    def __init__(self):

        self.expenses = []

    def add_expense(
        self,
        title: str,
        amount: float,
        category: str
    ):

        expense = {
            "expense_id": str(uuid.uuid4()),
            "title": title,
            "amount": amount,
            "category": category,
            "created_at": datetime.utcnow().isoformat()
        }

        self.expenses.append(expense)

        logger.info(f"Expense added: {title}")

        return expense

    def delete_expense(
        self,
        expense_id: str
    ):

        self.expenses = [
            expense for expense in self.expenses
            if expense["expense_id"] != expense_id
        ]

        return {
            "success": True
        }

    def get_expenses(self):

        return self.expenses