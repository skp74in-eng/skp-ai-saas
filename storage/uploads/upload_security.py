class UploadSecurity:
    async def scan(self, filename: str):
        return {
            "file": filename,
            "safe": True
        }

upload_security = UploadSecurity()