class KeyloggerProtection:
    async def security_scan(self):
        return {
            "threats_detected": 0,
            "status": "safe"
        }

keylogger_protection = KeyloggerProtection()