import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ChartGenerator:

    @staticmethod
    def line_chart(
        labels: list,
        values: list
    ):

        chart = {
            "type": "line",
            "labels": labels,
            "values": values,
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("Line chart generated")

        return chart

    @staticmethod
    def bar_chart(
        labels: list,
        values: list
    ):

        chart = {
            "type": "bar",
            "labels": labels,
            "values": values,
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("Bar chart generated")

        return chart

    @staticmethod
    def pie_chart(
        labels: list,
        values: list
    ):

        chart = {
            "type": "pie",
            "labels": labels,
            "values": values,
            "generated_at": datetime.utcnow().isoformat()
        }

        logger.info("Pie chart generated")

        return chart