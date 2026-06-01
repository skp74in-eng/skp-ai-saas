from database.models import User


class SubscriptionService:

    @staticmethod
    def upgrade_user_to_pro(db, user):
        user.role = "pro"
        db.commit()
        db.refresh(user)
        return user

    @staticmethod
    def is_pro(user):
        return user.role == "pro"