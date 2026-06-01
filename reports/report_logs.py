import logging

logging.basicConfig(level=logging.INFO)

class ReportLogger:
    def log(self, message: str):
        logging.info(f"[REPORT] {message}")