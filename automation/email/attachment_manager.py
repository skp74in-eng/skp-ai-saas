class AttachmentManager:
    async def upload_attachment(
        self,
        filename: str
    ):
        return {
            "file": filename,
            "status": "uploaded"
        }

    async def validate_attachment(
        self,
        filename: str
    ):
        return {
            "file": filename,
            "valid": True
        }


attachment_manager = AttachmentManager()