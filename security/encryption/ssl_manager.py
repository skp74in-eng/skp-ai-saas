class SSLManager:
    async def verify_ssl(self):
        return {
            "ssl": "valid"
        }

ssl_manager = SSLManager()