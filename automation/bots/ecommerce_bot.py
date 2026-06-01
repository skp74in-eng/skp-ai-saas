class EcommerceBot:
    async def handle_order(self, order_id: str):
        return {
            "order_id": order_id,
            "status": "processed"
        }

ecommerce_bot = EcommerceBot()