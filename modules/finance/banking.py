import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BankingSystem:

    def __init__(self):

        self.transactions = []

    def deposit(
        self,
        account_name: str,
        amount: float
    ):

        transaction = {
            "transaction_id": str(uuid.uuid4()),
            "type": "deposit",
            "account_name": account_name,
            "amount": amount,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.transactions.append(transaction)

        logger.info(f"Deposit successful: {amount}")

        return transaction

    def withdraw(
        self,
        account_name: str,
        amount: float
    ):

        transaction = {
            "transaction_id": str(uuid.uuid4()),
            "type": "withdraw",
            "account_name": account_name,
            "amount": amount,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.transactions.append(transaction)

        logger.info(f"Withdrawal successful: {amount}")

        return transaction

    def transfer(
        self,
        from_account: str,
        to_account: str,
        amount: float
    ):

        transaction = {
            "transaction_id": str(uuid.uuid4()),
            "type": "transfer",
            "from_account": from_account,
            "to_account": to_account,
            "amount": amount,
            "timestamp": datetime.utcnow().isoformat()
        }

        self.transactions.append(transaction)

        logger.info(
            f"Transfer successful: {amount}"
        )

        return transaction

    def get_transactions(self):

        return self.transactions