from datetime import datetime
from typing import Dict, Any

from .profit_loss_analyzer import ProfitLossAnalyzer
from .cashflow_engine import CashflowEngine
from .gst_report_engine import GSTReportEngine


class FinanceReport:

    def __init__(self):
        self.profit_loss = ProfitLossAnalyzer()
        self.cashflow = CashflowEngine()
        self.gst = GSTReportEngine()

    def generate_report(self, data: Dict[str, Any]) -> Dict[str, Any]:

        report = {
            "generated_at": datetime.utcnow().isoformat(),
            "profit_loss": self.profit_loss.analyze(data),
            "cashflow": self.cashflow.generate(data),
            "gst": self.gst.generate(data),
            "financial_health": self._health_score(data)
        }

        return report

    def _health_score(self, data):

        revenue = float(data.get("revenue", 0))
        expenses = float(data.get("expenses", 0))

        if revenue <= 0:
            return "critical"

        ratio = (revenue - expenses) / revenue

        if ratio > 0.30:
            return "excellent"

        if ratio > 0.15:
            return "good"

        if ratio > 0:
            return "average"

        return "poor"