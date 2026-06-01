import datetime

class ReportGenerator:
    def generate(self, module: str, data: dict):
        return {
            "module": module,
            "timestamp": str(datetime.datetime.utcnow()),
            "summary": self._create_summary(data),
            "raw_data": data
        }

    def _create_summary(self, data):
        if not data:
            return "No data available"
        return f"Generated report with {len(data)} records"