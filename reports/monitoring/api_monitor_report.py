from datetime import datetime
from typing import Dict, List


class APIMonitorReport:
    """
    API Monitoring & Analytics
    """

    def __init__(self):
        self.requests: List[Dict] = []

    def log_request(
        self,
        endpoint: str,
        method: str,
        status_code: int,
        response_time: float
    ):

        self.requests.append(
            {
                "timestamp": datetime.utcnow().isoformat(),
                "endpoint": endpoint,
                "method": method,
                "status_code": status_code,
                "response_time": response_time,
            }
        )

    def generate_report(self):

        total = len(self.requests)

        success = len(
            [r for r in self.requests if 200 <= r["status_code"] < 400]
        )

        failed = total - success

        avg_response = (
            sum(r["response_time"] for r in self.requests) / total
            if total
            else 0
        )

        return {
            "timestamp": datetime.utcnow().isoformat(),
            "total_requests": total,
            "successful_requests": success,
            "failed_requests": failed,
            "average_response_time": round(avg_response, 3),
            "success_rate": round(
                (success / total * 100) if total else 0,
                2,
            ),
        }