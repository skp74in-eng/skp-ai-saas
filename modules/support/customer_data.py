import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CustomerDataManager:

    def __init__(self):

        self.data = {}

    def save_customer_data(
        self,
        customer_id: str,
        payload: dict
    ):

        self.data[customer_id] = {
            "payload": payload,
            "updated_at": datetime.utcnow().isoformat()
        }

        logger.info(f"Customer data saved: {customer_id}")

        return {
            "success": True
        }

    def get_customer_data(
        self,
        customer_id: str
    ):

        return self.data.get(customer_id)

    def delete_customer_data(
        self,
        customer_id: str
    ):

        if customer_id in self.data:

            del self.data[customer_id]

        return {
            "success": True
        }