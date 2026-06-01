import os
import time

class ReportCleanup:
    def clean_old_reports(self, path="storage/reports", days=7):
        now = time.time()

        for root, dirs, files in os.walk(path):
            for file in files:
                file_path = os.path.join(root, file)
                if now - os.path.getmtime(file_path) > days * 86400:
                    os.remove(file_path)