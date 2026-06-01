class Validators:
    @staticmethod
    def validate_email(email: str):
        return "@" in email

    @staticmethod
    def validate_text(value: str):
        return bool(value and value.strip())

validators = Validators()