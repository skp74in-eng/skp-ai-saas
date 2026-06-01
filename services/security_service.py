import secrets


class SecurityService:

    @staticmethod
    def generate_api_key():

        return secrets.token_hex(32)

    @staticmethod
    def generate_secret():

        return secrets.token_urlsafe(64)