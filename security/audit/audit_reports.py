class AuditReports:
    async def generate_report(self):
        return {
            "report": "generated"
        }

audit_reports = AuditReports()