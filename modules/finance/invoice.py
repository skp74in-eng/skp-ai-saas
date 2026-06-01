import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class InvoiceManager:

    def __init__(self):

        self.invoices = []

    def create_invoice(
        self,
        customer_name: str,
        items: list,
        gst_percent: float = 18
    ):

        subtotal = sum(
            item["price"] * item["quantity"]
            for item in items
        )

        gst_amount = (subtotal * gst_percent) / 100

        total = subtotal + gst_amount

        invoice = {
            "invoice_id": str(uuid.uuid4()),
            "customer_name": customer_name,
            "items": items,
            "subtotal": subtotal,
            "gst_percent": gst_percent,
            "gst_amount": gst_amount,
            "total": total,
            "status": "unpaid",
            "created_at": datetime.utcnow().isoformat()
        }

        self.invoices.append(invoice)

        logger.info(f"Invoice created for {customer_name}")

        return invoice

    def mark_paid(self, invoice_id: str):

        for invoice in self.invoices:

            if invoice["invoice_id"] == invoice_id:

                invoice["status"] = "paid"

                return {
                    "success": True,
                    "invoice": invoice
                }

        return {
            "success": False,
            "error": "Invoice not found"
        }

    def get_all_invoices(self):

        return self.invoices