class CertificateManager:
    async def validate_certificate(self):
        return {
            "valid": True
        }

certificate_manager = CertificateManager()