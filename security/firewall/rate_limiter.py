class RateLimiter:
    async def check_limit(self, identifier: str):
        return {
            "identifier": identifier,
            "allowed": True
        }

rate_limiter = RateLimiter()