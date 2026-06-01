from datetime import datetime
from typing import Dict, List, Any


class AuditReport:

    def generate_report(
        self,
        audits: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        total = len(audits)

        passed = 0
        failed = 0

        categories = {}

        for audit in audits:

            status = audit.get(
                "status",
                "failed"
            )

            category = audit.get(
                "category",
                "general"
            )

            categories[
                category
            ] = (
                categories.get(
                    category,
                    0
                ) + 1
            )

            if status == "passed":
                passed += 1
            else:
                failed += 1

        pass_rate = (
            (passed / total) * 100
            if total else 0
        )

        return {
            "generated_at":
                datetime.utcnow().isoformat(),

            "total_audits":
                total,

            "passed_audits":
                passed,

            "failed_audits":
                failed,

            "pass_rate":
                round(pass_rate, 2),

            "categories":
                categories,

            "audit_health":
                self._audit_health(
                    pass_rate
                )
        }

    def _audit_health(
        self,
        pass_rate
    ):

        if pass_rate >= 95:
            return "excellent"

        if pass_rate >= 80:
            return "good"

        if pass_rate >= 60:
            return "warning"

        return "critical"