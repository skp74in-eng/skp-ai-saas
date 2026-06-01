class ProcessManager:
    async def list_processes(self):
        return {
            "processes": []
        }

process_manager = ProcessManager()