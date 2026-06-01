import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CouponManager:

    def __init__(self):

        self.coupons = []

    def create_coupon(
        self,
        code: str,
        discount_percent: float,
        expiry_date: str
    ):

        coupon = {
            "coupon_id": str(uuid.uuid4()),
            "code": code,
            "discount_percent": discount_percent,
            "expiry_date": expiry_date,
            "status": "active",
            "created_at": datetime.utcnow().isoformat()
        }

        self.coupons.append(coupon)

        logger.info(f"Coupon created: {code}")

        return coupon

    def validate_coupon(
        self,
        code: str
    ):

        for coupon in self.coupons:

            if coupon["code"] == code:

                return {
                    "success": True,
                    "coupon": coupon
                }

        return {
            "success": False,
            "error": "Invalid coupon"
        }

    def get_coupons(self):

        return self.coupons