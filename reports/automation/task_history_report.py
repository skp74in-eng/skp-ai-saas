from datetime import datetime
from typing import Dict, List, Any


class TaskHistoryReport:

    def generate_report(
        self,
        tasks: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        total = len(tasks)

        completed = 0
        pending = 0
        failed = 0

        priorities = {
            "high": 0,
            "medium": 0,
            "low": 0
        }

        for task in tasks:

            status = task.get(
                "status",
                "pending"
            )

            priority = task.get(
                "priority",
                "medium"
            )

            if status == "completed":
                completed += 1

            elif status == "failed":
                failed += 1

            else:
                pending += 1

            if priority in priorities:
                priorities[priority] += 1

        completion_rate = (
            (completed / total) * 100
            if total else 0
        )

        return {
            "generated_at":
                datetime.utcnow().isoformat(),

            "total_tasks":
                total,

            "completed_tasks":
                completed,

            "pending_tasks":
                pending,

            "failed_tasks":
                failed,

            "completion_rate":
                round(completion_rate, 2),

            "priority_distribution":
                priorities,

            "health":
                self._health(
                    completion_rate
                )
        }

    def _health(self, rate):

        if rate >= 90:
            return "excellent"

        if rate >= 70:
            return "good"

        if rate >= 50:
            return "average"

        return "needs_attention"