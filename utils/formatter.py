class Formatter:
    @staticmethod
    def success(data):
        return {
            "success": True,
            "data": data
        }

    @staticmethod
    def error(message):
        return {
            "success": False,
            "error": message
        }

formatter = Formatter()