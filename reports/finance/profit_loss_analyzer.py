from typing import Dict, Any


class ProfitLossAnalyzer:

    def analyze(self, data: Dict[str, Any]) -> Dict[str, Any]:

        revenue = float(data.get("revenue", 0))
        expenses = float(data.get("expenses", 0))

        profit = revenue - expenses

        if revenue > 0:
            margin = round((profit / revenue) * 100, 2)
        else:
            margin = 0

        status = self._status(profit)

        return {
            "revenue": revenue,
            "expenses": expenses,
            "profit": profit,
            "profit_margin_percent": margin,
            "status": status
        }

    def _status(self, profit):

        if profit > 0:
            return "profit"

        if profit < 0:
            return "loss"

        return "break_even"