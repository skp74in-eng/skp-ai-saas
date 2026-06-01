import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CustomerManager:

    def __init__(self):

        self.customers = []

    def add_customer(
        self,
        name: str,
        email: str,
        phone: str
    ):

        customer = {
            "customer_id": str(uuid.uuid4()),
            "name": name,
            "email": email,
            "phone": phone,
            "joined_at": datetime.utcnow().isoformat()
        }

        self.customers.append(customer)

        logger.info(f"Customer added: {name}")

        return customer

    def update_customer(
        self,
        customer_id: str,
        data: dict
    ):

        for customer in self.customers:

            if customer["customer_id"] == customer_id:

                customer.update(data)

                return {
                    "success": True,
                    "customer": customer
                }

        return {
            "success": False,
            "error": "Customer not found"
        }

    def get_customers(self):

        return self.customers