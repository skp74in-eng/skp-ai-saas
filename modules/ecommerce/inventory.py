import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class InventoryManager:

    def __init__(self):

        self.inventory = {}

    def add_item(
        self,
        product_name: str,
        quantity: int
    ):

        self.inventory[product_name] = {
            "quantity": quantity,
            "updated_at": datetime.utcnow().isoformat()
        }

        logger.info(
            f"Inventory updated: {product_name}"
        )

        return {
            "success": True
        }

    def reduce_stock(
        self,
        product_name: str,
        quantity: int
    ):

        if product_name not in self.inventory:

            return {
                "success": False,
                "error": "Product not found"
            }

        self.inventory[product_name]["quantity"] -= quantity

        return {
            "success": True
        }

    def get_inventory(self):

        return self.inventory