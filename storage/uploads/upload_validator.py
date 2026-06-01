class UploadValidator:
    async def validate(self, filename: str):
        allowed = [".jpg", ".png", ".pdf", ".txt", ".docx"]
        return {
            "filename": filename,
            "valid": any(filename.endswith(ext) for ext in allowed)
        }

upload_validator = UploadValidator()