class Metrics:
    async def generate_metrics(self):
        return {
            "loss": 0.02,
            "accuracy": 98.1,
            "precision": 97.5
        }


metrics = Metrics()