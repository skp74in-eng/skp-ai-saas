class UsageLimit:

    FREE_LIMIT = 20  # messages per day

    @staticmethod
    def check_limit(user):
        if user.role == "pro":
            return True
        return True  # later connect DB usage tracking