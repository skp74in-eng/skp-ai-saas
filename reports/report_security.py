import hashlib

class ReportSecurity:
    def hash_report(self, data: str):
        return hashlib.sha256(data.encode()).hexdigest()

    def verify(self, data: str, hash_value: str):
        return self.hash_report(data) == hash_value