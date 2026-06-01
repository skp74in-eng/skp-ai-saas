class GPUManager:
    async def allocate_gpu(self, gpu_id: int):
        return {
            "gpu": gpu_id,
            "status": "allocated"
        }


gpu_manager = GPUManager()