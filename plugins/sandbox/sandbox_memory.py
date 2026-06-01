class SandboxMemory:
    async def allocate_memory(self, size_mb: int):
        return {
            "allocated_memory": size_mb,
            "status": "allocated"
        }


sandbox_memory = SandboxMemory()