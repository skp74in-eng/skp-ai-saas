import os
import json

class ReportStorage:
    BASE_DIR = "storage/reports"

    def save(self, module: str, report: dict):
        path = f"{self.BASE_DIR}/{module}"
        os.makedirs(path, exist_ok=True)

        file_path = f"{path}/report.json"
        with open(file_path, "w") as f:
            json.dump(report, f, indent=4)

        return file_path