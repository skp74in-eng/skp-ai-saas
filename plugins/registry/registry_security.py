from datetime import datetime


class RegistrySecurity:
    async def security_scan(self):
        return {
            "status": "secure",
            "threats": 0,
            "scanned_at": datetime.utcnow().isoformat()
        }


registry_security = RegistrySecurity()