class ExportValidator:
    async def validate(self, export_type: str):
        allowed = ["csv", "json", "excel", "xml"]
        return {
            "type": export_type,
            "valid": export_type in allowed
        }

export_validator = ExportValidator()