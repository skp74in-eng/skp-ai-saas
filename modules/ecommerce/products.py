import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ProductManager:

    def __init__(self):

        self.products = []

    def create_product(
        self,
        name: str,
        price: float,
        stock: int,
        category: str
    ):

        product = {
            "product_id": str(uuid.uuid4()),
            "name": name,
            "price": price,
            "stock": stock,
            "category": category,
            "status": "active",
            "created_at": datetime.utcnow().isoformat()
        }

        self.products.append(product)

        logger.info(f"Product created: {name}")

        return product

    def update_stock(
        self,
        product_id: str,
        stock: int
    ):

        for product in self.products:

            if product["product_id"] == product_id:

                product["stock"] = stock

                return {
                    "success": True,
                    "product": product
                }

        return {
            "success": False,
            "error": "Product not found"
        }

    def get_products(self):

        return self.products