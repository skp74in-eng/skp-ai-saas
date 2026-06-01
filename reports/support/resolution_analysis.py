from datetime import datetime
from statistics import mean
from typing import List, Dict, Any


class ResolutionAnalysis:
    """
    Enterprise Resolution Performance Analyzer
    """

    def __init__(self, tickets: List[Dict[str, Any]]):
        self.tickets = tickets

    def generate(self) -> Dict[str, Any]:

        resolved = [
            t for t in self.tickets
            if t.get("resolution_hours") is not None
        ]

        resolution_times = [
            t["resolution_hours"]
            for t in resolved
        ]

        avg_resolution_time = (
            round(mean(resolution_times), 2)
            if resolution_times
            else 0
        )

        sla_met = len(
            [
                t
                for t in resolved
                if t.get("resolution_hours", 0)
                <= t.get("sla_hours", 24)
            ]
        )

        total_resolved = len(resolved)

        sla_percentage = (
            round((sla_met / total_resolved) * 100, 2)
            if total_resolved
            else 0
        )

        fastest = (
            min(resolution_times)
            if resolution_times
            else 0
        )

        slowest = (
            max(resolution_times)
            if resolution_times
            else 0
        )

        return {
            "report_type": "resolution_analysis",
            "generated_at": datetime.utcnow().isoformat(),
            "total_resolved_tickets": total_resolved,
            "average_resolution_time_hours": avg_resolution_time,
            "fastest_resolution_hours": fastest,
            "slowest_resolution_hours": slowest,
            "sla_compliance_percentage": sla_percentage,
            "performance": (
                "Excellent"
                if sla_percentage >= 95
                else "Good"
                if sla_percentage >= 80
                else "Needs Improvement"
            ),
        }