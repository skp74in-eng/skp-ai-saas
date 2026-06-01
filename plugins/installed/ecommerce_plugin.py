from typing import Dict, List
from datetime import datetime


class EcommercePlugin:
    def __init__(self):
        self.name = "Ecommerce Plugin"

    async def create_product(self, data: Dict):
        return {
            "status": "created",
            "product": data,
            "created_at": datetime.utcnow().isoformat()
        }

    async def get_orders(self) -> List[Dict]:
        return []


plugin = EcommercePlugin()