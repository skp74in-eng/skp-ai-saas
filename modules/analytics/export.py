import csv
import json
import logging

logger = logging.getLogger(__name__)


class AnalyticsExport:

    @staticmethod
    def export_csv(
        filename: str,
        rows: list
    ):

        if not rows:
            return False

        keys = rows[0].keys()

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=keys
            )

            writer.writeheader()
            writer.writerows(rows)

        logger.info(
            f"CSV exported: {filename}"
        )

        return True

    @staticmethod
    def export_json(
        filename: str,
        data
    ):

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )

        logger.info(
            f"JSON exported: {filename}"
        )

        return True