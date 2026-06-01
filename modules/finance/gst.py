import logging

logger = logging.getLogger(__name__)


class GSTManager:

    @staticmethod
    def calculate_gst(
        amount: float,
        gst_percent: float
    ):

        gst_amount = (
            amount * gst_percent
        ) / 100

        total = amount + gst_amount

        return {
            "amount": amount,
            "gst_percent": gst_percent,
            "gst_amount": gst_amount,
            "total": total
        }

    @staticmethod
    def split_gst(
        gst_amount: float
    ):

        cgst = gst_amount / 2
        sgst = gst_amount / 2

        return {
            "cgst": cgst,
            "sgst": sgst
        }

    @staticmethod
    def generate_gst_summary(
        invoices: list
    ):

        total_tax = sum(
            invoice["gst_amount"]
            for invoice in invoices
        )

        taxable_amount = sum(
            invoice["subtotal"]
            for invoice in invoices
        )

        return {
            "taxable_amount": taxable_amount,
            "total_gst": total_tax
        }