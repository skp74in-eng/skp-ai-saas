from typing import Dict, Any


class GSTReportEngine:

    def generate(self, data: Dict[str, Any]) -> Dict[str, Any]:

        taxable_amount = float(data.get("taxable_amount", 0))
        gst_rate = float(data.get("gst_rate", 18))

        gst_amount = (taxable_amount * gst_rate) / 100

        return {
            "taxable_amount": taxable_amount,
            "gst_rate": gst_rate,
            "gst_amount": round(gst_amount, 2),
            "total_amount": round(
                taxable_amount + gst_amount,
                2
            )
        }