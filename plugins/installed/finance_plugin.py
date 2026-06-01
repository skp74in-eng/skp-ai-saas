from datetime import datetime
from typing import Dict


class FinancePlugin:
    def __init__(self):
        self.name = "Finance Plugin"

    async def generate_invoice(self, invoice_data: Dict):
        return {
            "invoice": invoice_data,
            "generated_at": datetime.utcnow().isoformat()
        }

    async def expense_report(self):
        return {
            "total_expense": 0,
            "currency": "INR"
        }


plugin = FinancePlugin()