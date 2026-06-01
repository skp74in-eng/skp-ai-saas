from reports.report_generator import ReportGenerator
from reports.report_storage import ReportStorage

class ReportsManager:
    def __init__(self):
        self.generator = ReportGenerator()
        self.storage = ReportStorage()

    def generate_full_report(self, module: str, data: dict):
        report = self.generator.generate(module, data)
        path = self.storage.save(module, report)
        return {"status": "success", "path": path}