class AuditExporter:
    async def export(self):
        return {
            "status": "exported"
        }

audit_exporter = AuditExporter()