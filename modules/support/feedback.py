import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class FeedbackManager:

    def __init__(self):

        self.feedbacks = []

    def submit_feedback(
        self,
        customer_name: str,
        rating: int,
        comment: str
    ):

        feedback = {
            "feedback_id": str(uuid.uuid4()),
            "customer_name": customer_name,
            "rating": rating,
            "comment": comment,
            "submitted_at": datetime.utcnow().isoformat()
        }

        self.feedbacks.append(feedback)

        logger.info(f"Feedback submitted by {customer_name}")

        return feedback

    def average_rating(self):

        if not self.feedbacks:
            return 0

        total = sum(
            item["rating"]
            for item in self.feedbacks
        )

        return round(
            total / len(self.feedbacks),
            2
        )

    def get_feedbacks(self):

        return self.feedbacks