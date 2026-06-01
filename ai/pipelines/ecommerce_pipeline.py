class EcommercePipeline:
    async def process_order(self, order_id: str):
        return {
            "order": order_id,
            "status": "processed"
        }


ecommerce_pipeline = EcommercePipeline()