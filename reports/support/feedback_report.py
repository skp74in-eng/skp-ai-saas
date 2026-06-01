from datetime import datetime
from statistics import mean
from collections import Counter
from typing import List, Dict, Any


class FeedbackReport:
    """
    Customer Feedback Analytics Engine
    """

    def __init__(self, feedbacks: List[Dict[str, Any]]):
        self.feedbacks = feedbacks

    def generate(self):

        ratings = [
            f.get("rating", 0)
            for f in self.feedbacks
            if f.get("rating") is not None
        ]

        avg_rating = round(mean(ratings), 2) if ratings else 0

        sentiments = Counter(
            f.get("sentiment", "neutral")
            for f in self.feedbacks
        )

        positive = sentiments.get("positive", 0)
        negative = sentiments.get("negative", 0)
        neutral = sentiments.get("neutral", 0)

        return {
            "report_type": "feedback_report",
            "generated_at": datetime.utcnow().isoformat(),
            "total_feedbacks": len(self.feedbacks),
            "average_rating": avg_rating,
            "sentiment_distribution": {
                "positive": positive,
                "neutral": neutral,
                "negative": negative,
            },
            "customer_satisfaction_score": round(
                (avg_rating / 5) * 100,
                2,
            ),
        }