import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class SupportAnalytics:

    @staticmethod
    def ticket_summary(
        tickets: list
    ):

        total = len(tickets)

        open_tickets = len([
            ticket for ticket in tickets
            if ticket["status"] == "open"
        ])

        closed_tickets = len([
            ticket for ticket in tickets
            if ticket["status"] == "closed"
        ])

        return {
            "total_tickets": total,
            "open_tickets": open_tickets,
            "closed_tickets": closed_tickets,
            "generated_at": datetime.utcnow().isoformat()
        }

    @staticmethod
    def customer_satisfaction(
        feedbacks: list
    ):

        if not feedbacks:
            return 0

        total = sum(
            feedback["rating"]
            for feedback in feedbacks
        )

        return round(
            total / len(feedbacks),
            2
        )