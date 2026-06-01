class ExportSecurity:
    async def scan(self, data: dict):
        return {
            "secure": True,
            "risk": "low"
        }

export_security = ExportSecurity()