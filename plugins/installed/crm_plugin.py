from datetime import datetime


class CRMPlugin:
    def __init__(self):
        self.name = "CRM Plugin"

    async def add_customer(self, customer_data: dict):
        return {
            "customer": customer_data,
            "status": "added",
            "created_at": datetime.utcnow().isoformat()
        }


plugin = CRMPlugin()