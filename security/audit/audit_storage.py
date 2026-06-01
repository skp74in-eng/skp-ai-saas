class AuditStorage:
    async def save(self, record: dict):
        return {
            "saved": True
        }

audit_storage = AuditStorage()