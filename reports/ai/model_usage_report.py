from datetime import datetime
from collections import Counter
from statistics import mean
from typing import List, Dict, Any


class ModelUsageReport:
    """
    Enterprise AI Model Usage Analytics
    """

    def __init__(self, usage_logs: List[Dict[str, Any]]):
        self.usage_logs = usage_logs

    def generate(self) -> Dict[str, Any]:

        total_requests = len(self.usage_logs)

        model_distribution = Counter(
            log.get("model", "unknown")
            for log in self.usage_logs
        )

        token_usage = sum(
            log.get("tokens", 0)
            for log in self.usage_logs
        )

        avg_tokens = (
            round(token_usage / total_requests, 2)
            if total_requests
            else 0
        )

        response_times = [
            log.get("response_time", 0)
            for log in self.usage_logs
        ]

        avg_response_time = (
            round(mean(response_times), 3)
            if response_times
            else 0
        )

        return {
            "report_type": "model_usage_report",
            "generated_at": datetime.utcnow().isoformat(),
            "total_requests": total_requests,
            "total_tokens": token_usage,
            "average_tokens_per_request": avg_tokens,
            "average_response_time": avg_response_time,
            "model_distribution": dict(model_distribution),
        }