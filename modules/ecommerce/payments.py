import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PaymentGateway:

    def __init__(self):

        self.transactions = []

    def process_payment(
        self,
        order_id: str,
        amount: float,
        payment_method: str
    ):

        transaction = {
            "transaction_id": str(uuid.uuid4()),
            "order_id": order_id,
            "amount": amount,
            "payment_method": payment_method,
            "status": "success",
            "timestamp": datetime.utcnow().isoformat()
        }

        self.transactions.append(transaction)

        logger.info(
            f"Payment processed for order {order_id}"
        )

        return transaction

    def refund_payment(
        self,
        transaction_id: str
    ):

        for transaction in self.transactions:

            if transaction["transaction_id"] == transaction_id:

                transaction["status"] = "refunded"

                return {
                    "success": True,
                    "transaction": transaction
                }

        return {
            "success": False,
            "error": "Transaction not found"
        }

    def get_transactions(self):

        return self.transactions