from datetime import datetime
from statistics import mean
from typing import List, Dict, Any


class InferenceReport:
    """
    Enterprise AI Inference Analytics
    """

    def __init__(self, inference_logs: List[Dict[str, Any]]):
        self.inference_logs = inference_logs

    def generate(self) -> Dict[str, Any]:

        total = len(self.inference_logs)

        latencies = [
            item.get("latency_ms", 0)
            for item in self.inference_logs
        ]

        avg_latency = (
            round(mean(latencies), 2)
            if latencies
            else 0
        )

        successful = len(
            [
                item
                for item in self.inference_logs
                if item.get("success") is True
            ]
        )

        failed = total - successful

        success_rate = (
            round((successful / total) * 100, 2)
            if total
            else 0
        )

        throughput = (
            round(total / 60, 2)
            if total
            else 0
        )

        return {
            "report_type": "inference_report",
            "generated_at": datetime.utcnow().isoformat(),
            "total_inferences": total,
            "successful": successful,
            "failed": failed,
            "success_rate": success_rate,
            "average_latency_ms": avg_latency,
            "throughput_per_minute": throughput,
        }