from typing import Dict


class TrafficAnalyzer:

    def analyze(
        self,
        traffic: Dict
    ) -> Dict:

        organic = int(
            traffic.get("organic", 0)
        )

        direct = int(
            traffic.get("direct", 0)
        )

        referral = int(
            traffic.get("referral", 0)
        )

        social = int(
            traffic.get("social", 0)
        )

        paid = int(
            traffic.get("paid", 0)
        )

        total = (
            organic +
            direct +
            referral +
            social +
            paid
        )

        organic_percentage = (
            (organic / total) * 100
            if total else 0
        )

        return {
            "total_visitors": total,
            "organic_visitors": organic,
            "direct_visitors": direct,
            "referral_visitors": referral,
            "social_visitors": social,
            "paid_visitors": paid,
            "organic_percentage": round(
                organic_percentage,
                2
            )
        }