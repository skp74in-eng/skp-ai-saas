from datetime import datetime
from uuid import uuid4

class Helpers:
    @staticmethod
    def generate_id():
        return str(uuid4())

    @staticmethod
    def timestamp():
        return datetime.utcnow().isoformat()

helpers = Helpers()