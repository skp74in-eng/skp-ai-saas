class ProcessManager:
    async def list_processes(self):
        return {
            "processes": []
        }

    async def kill_process(self, pid: int):
        return {
            "pid": pid,
            "status": "terminated"
        }


process_manager = ProcessManager()