from typing import List, Dict


class RevenueTracker:

    def analyze(
        self,
        orders: List[Dict]
    ) -> Dict:

        revenue = 0
        refunds = 0

        for order in orders:

            revenue += float(
                order.get(
                    "amount",
                    0
                )
            )

            refunds += float(
                order.get(
                    "refund",
                    0
                )
            )

        net_revenue = revenue - refunds

        average_order_value = (
            revenue / len(orders)
            if orders else 0
        )

        return {
            "total_revenue": round(
                revenue,
                2
            ),
            "refund_amount": round(
                refunds,
                2
            ),
            "net_revenue": round(
                net_revenue,
                2
            ),
            "average_order_value": round(
                average_order_value,
                2
            )
        }