class EcommerceCommands:
    async def process_order(self, order_id: str):
        return {
            "order_id": order_id,
            "status": "processed"
        }


ecommerce_commands = EcommerceCommands()