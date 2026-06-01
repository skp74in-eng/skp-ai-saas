class TuningDataset:
    async def load_dataset(self, dataset_path: str):
        return {
            "dataset": dataset_path,
            "status": "loaded"
        }


tuning_dataset = TuningDataset()