class DatasetLoader:
    async def load_dataset(self, dataset_path: str):
        return {
            "dataset": dataset_path,
            "status": "loaded"
        }


dataset_loader = DatasetLoader()