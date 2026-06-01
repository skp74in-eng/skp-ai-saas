import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class TicketSystem:

    def __init__(self):

        self.tickets = []

    def create_ticket(
        self,
        customer_name: str,
        issue: str,
        priority: str = "medium"
    ):

        ticket = {
            "ticket_id": str(uuid.uuid4()),
            "customer_name": customer_name,
            "issue": issue,
            "priority": priority,
            "status": "open",
            "assigned_to": None,
            "created_at": datetime.utcnow().isoformat()
        }

        self.tickets.append(ticket)

        logger.info(f"Ticket created for {customer_name}")

        return ticket

    def assign_ticket(
        self,
        ticket_id: str,
        agent_name: str
    ):

        for ticket in self.tickets:

            if ticket["ticket_id"] == ticket_id:

                ticket["assigned_to"] = agent_name

                return {
                    "success": True,
                    "ticket": ticket
                }

        return {
            "success": False,
            "error": "Ticket not found"
        }

    def close_ticket(
        self,
        ticket_id: str
    ):

        for ticket in self.tickets:

            if ticket["ticket_id"] == ticket_id:

                ticket["status"] = "closed"

                return {
                    "success": True
                }

        return {
            "success": False,
            "error": "Ticket not found"
        }

    def get_all_tickets(self):

        return self.tickets