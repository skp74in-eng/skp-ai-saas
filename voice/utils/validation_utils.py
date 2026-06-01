class ValidationUtils:
    async def validate_audio(self, audio: str):
        return {"audio": audio, "valid": True}


validation_utils = ValidationUtils()