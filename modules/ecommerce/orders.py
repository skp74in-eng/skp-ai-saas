import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class OrderManager:

    def __init__(self):

        self.orders = []

    def create_order(
        self,
        customer_name: str,
        products: list,
        total_amount: float
    ):

        order = {
            "order_id": str(uuid.uuid4()),
            "customer_name": customer_name,
            "products": products,
            "total_amount": total_amount,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat()
        }

        self.orders.append(order)

        logger.info(f"Order created for {customer_name}")

        return order

    def update_status(
        self,
        order_id: str,
        status: str
    ):

        for order in self.orders:

            if order["order_id"] == order_id:

                order["status"] = status

                return {
                    "success": True,
                    "order": order
                }

        return {
            "success": False,
            "error": "Order not found"
        }

    def get_orders(self):

        return self.orders