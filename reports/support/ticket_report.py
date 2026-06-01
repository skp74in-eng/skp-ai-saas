from datetime import datetime
from collections import Counter
from typing import List, Dict, Any


class TicketReport:
    """
    Enterprise Support Ticket Reporting Engine
    """

    def __init__(self, tickets: List[Dict[str, Any]]):
        self.tickets = tickets

    def generate(self) -> Dict[str, Any]:

        total = len(self.tickets)

        open_tickets = len(
            [t for t in self.tickets if t.get("status") == "open"]
        )

        closed_tickets = len(
            [t for t in self.tickets if t.get("status") == "closed"]
        )

        in_progress = len(
            [t for t in self.tickets if t.get("status") == "in_progress"]
        )

        priorities = Counter(
            t.get("priority", "unknown")
            for t in self.tickets
        )

        categories = Counter(
            t.get("category", "general")
            for t in self.tickets
        )

        return {
            "report_type": "ticket_report",
            "generated_at": datetime.utcnow().isoformat(),
            "summary": {
                "total_tickets": total,
                "open_tickets": open_tickets,
                "closed_tickets": closed_tickets,
                "in_progress": in_progress,
            },
            "priority_distribution": dict(priorities),
            "category_distribution": dict(categories),
        }