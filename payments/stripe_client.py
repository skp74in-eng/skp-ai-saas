import stripe
from core.config import settings

stripe.api_key = settings.STRIPE_SECRET_KEY


class StripeClient:

    @staticmethod
    def create_checkout_session(user_email: str):
        return stripe.checkout.Session.create(
            payment_method_types=["card"],
            mode="subscription",
            customer_email=user_email,
            line_items=[
                {
                    "price": settings.STRIPE_PRICE_ID_PRO,
                    "quantity": 1,
                }
            ],
            success_url="http://localhost:5173/success",
            cancel_url="http://localhost:5173/cancel",
        )