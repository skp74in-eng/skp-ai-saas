from datetime import datetime
from typing import Dict, Any

from .order_analysis import OrderAnalysis
from .revenue_tracker import RevenueTracker
from .product_performance import ProductPerformance


class SalesReport:

    def __init__(self):
        self.order_analysis = OrderAnalysis()
        self.revenue_tracker = RevenueTracker()
        self.product_performance = ProductPerformance()

    def generate_report(
        self,
        data: Dict[str, Any]
    ) -> Dict[str, Any]:

        orders = self.order_analysis.analyze(
            data.get("orders", [])
        )

        revenue = self.revenue_tracker.analyze(
            data.get("orders", [])
        )

        products = self.product_performance.analyze(
            data.get("products", [])
        )

        return {
            "generated_at": datetime.utcnow().isoformat(),
            "sales_summary": {
                "total_orders": orders["total_orders"],
                "completed_orders": orders["completed_orders"],
                "cancelled_orders": orders["cancelled_orders"]
            },
            "revenue_summary": revenue,
            "product_summary": products,
            "business_health": self._health_score(
                revenue["total_revenue"]
            )
        }

    def _health_score(self, revenue):

        if revenue >= 1000000:
            return "excellent"

        if revenue >= 500000:
            return "good"

        if revenue >= 100000:
            return "average"

        return "growth_needed"