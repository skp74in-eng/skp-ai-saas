class SnapshotManager:
    async def create_snapshot(self):
        return {
            "snapshot": "created"
        }

snapshot_manager = SnapshotManager()