from datetime import datetime


class TensorboardLogger:
    async def log_metrics(self, metrics_data: dict):
        return {
            "metrics": metrics_data,
            "logged_at": datetime.utcnow().isoformat()
        }


tensorboard_logger = TensorboardLogger()