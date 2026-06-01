import json
import os

class ReportExporter:
    def export_json(self, report: dict, filename: str):
        os.makedirs("exports", exist_ok=True)
        path = f"exports/{filename}.json"

        with open(path, "w") as f:
            json.dump(report, f, indent=4)

        return path