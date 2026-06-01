class ResourceLimiter:
    async def limit_resources(self, cpu: int, memory: int):
        return {
            "cpu_limit": cpu,
            "memory_limit": memory,
            "status": "applied"
        }


resource_limiter = ResourceLimiter()