from typing import List, Dict


class OrderAnalysis:

    def analyze(
        self,
        orders: List[Dict]
    ) -> Dict:

        total_orders = len(orders)

        completed = 0
        pending = 0
        cancelled = 0

        for order in orders:

            status = str(
                order.get(
                    "status",
                    ""
                )
            ).lower()

            if status == "completed":
                completed += 1

            elif status == "pending":
                pending += 1

            elif status == "cancelled":
                cancelled += 1

        completion_rate = (
            (completed / total_orders) * 100
            if total_orders else 0
        )

        return {
            "total_orders": total_orders,
            "completed_orders": completed,
            "pending_orders": pending,
            "cancelled_orders": cancelled,
            "completion_rate": round(
                completion_rate,
                2
            )
        }