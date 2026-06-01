import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ForecastingEngine:

    @staticmethod
    def moving_average(
        data: list,
        window: int = 3
    ):

        if len(data) < window:
            return []

        averages = []

        for i in range(
            len(data) - window + 1
        ):

            avg = sum(
                data[i:i + window]
            ) / window

            averages.append(round(avg, 2))

        logger.info(
            "Moving average forecast generated"
        )

        return averages

    @staticmethod
    def predict_growth(
        current_value: float,
        growth_rate: float,
        periods: int
    ):

        predictions = []

        value = current_value

        for _ in range(periods):

            value += value * (
                growth_rate / 100
            )

            predictions.append(
                round(value, 2)
            )

        return {
            "predictions": predictions,
            "generated_at": datetime.utcnow().isoformat()
        }