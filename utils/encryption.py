import hashlib

class Encryption:
    @staticmethod
    def hash_text(text: str):
        return hashlib.sha256(text.encode()).hexdigest()

encryption = Encryption()