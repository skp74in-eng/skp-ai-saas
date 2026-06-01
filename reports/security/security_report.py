from datetime import datetime
from typing import Dict, Any

from .threat_analysis import ThreatAnalysis
from .audit_report import AuditReport


class SecurityReport:

    def __init__(self):
        self.threat_analyzer = ThreatAnalysis()
        self.audit_analyzer = AuditReport()

    def generate_report(
        self,
        security_data: Dict[str, Any]
    ) -> Dict[str, Any]:

        threat_report = self.threat_analyzer.analyze(
            security_data.get("threats", [])
        )

        audit_report = self.audit_analyzer.generate_report(
            security_data.get("audits", [])
        )

        security_score = self._calculate_security_score(
            threat_report,
            audit_report
        )

        return {
            "generated_at":
                datetime.utcnow().isoformat(),

            "security_score":
                security_score,

            "security_status":
                self._security_status(
                    security_score
                ),

            "threat_analysis":
                threat_report,

            "audit_analysis":
                audit_report
        }

    def _calculate_security_score(
        self,
        threats,
        audits
    ):

        score = 100

        score -= threats.get(
            "critical_threats",
            0
        ) * 15

        score -= threats.get(
            "high_threats",
            0
        ) * 8

        score -= audits.get(
            "failed_audits",
            0
        ) * 5

        return max(score, 0)

    def _security_status(
        self,
        score
    ):

        if score >= 90:
            return "excellent"

        if score >= 75:
            return "good"

        if score >= 50:
            return "warning"

        return "critical"