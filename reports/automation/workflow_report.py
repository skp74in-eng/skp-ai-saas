from datetime import datetime
from typing import Dict, List, Any


class WorkflowReport:

    def generate_report(
        self,
        workflows: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        total = len(workflows)

        active = sum(
            1 for w in workflows
            if w.get("status") == "active"
        )

        completed = sum(
            1 for w in workflows
            if w.get("status") == "completed"
        )

        failed = sum(
            1 for w in workflows
            if w.get("status") == "failed"
        )

        success_rate = (
            (completed / total) * 100
            if total else 0
        )

        avg_runtime = (
            sum(
                w.get("runtime", 0)
                for w in workflows
            ) / total
            if total else 0
        )

        return {
            "generated_at":
                datetime.utcnow().isoformat(),

            "total_workflows": total,
            "active_workflows": active,
            "completed_workflows": completed,
            "failed_workflows": failed,

            "success_rate":
                round(success_rate, 2),

            "average_runtime":
                round(avg_runtime, 2),

            "status":
                self._status(success_rate)
        }

    def _status(self, rate):

        if rate >= 90:
            return "excellent"

        if rate >= 75:
            return "good"

        if rate >= 50:
            return "average"

        return "critical"