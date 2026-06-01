class APIFirewall:
    async def protect_endpoint(self, endpoint: str):
        return {
            "endpoint": endpoint,
            "protected": True
        }

api_firewall = APIFirewall()