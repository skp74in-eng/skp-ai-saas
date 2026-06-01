from typing import Dict, Any


class CashflowEngine:

    def generate(self, data: Dict[str, Any]) -> Dict[str, Any]:

        inflow = float(data.get("cash_inflow", 0))
        outflow = float(data.get("cash_outflow", 0))

        net_cashflow = inflow - outflow

        return {
            "cash_inflow": inflow,
            "cash_outflow": outflow,
            "net_cashflow": net_cashflow,
            "cashflow_status": self._status(net_cashflow)
        }

    def _status(self, amount):

        if amount > 0:
            return "positive"

        if amount < 0:
            return "negative"

        return "neutral"