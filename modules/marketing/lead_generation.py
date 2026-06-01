import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class LeadGeneration:

    def __init__(self):

        self.leads = []

    def add_lead(
        self,
        name: str,
        email: str,
        source: str
    ):

        lead = {
            "id": str(uuid.uuid4()),
            "name": name,
            "email": email,
            "source": source,
            "status": "new",
            "created_at": datetime.utcnow().isoformat()
        }

        self.leads.append(lead)

        logger.info(f"Lead added: {name}")

        return lead

    def update_status(
        self,
        lead_id: str,
        status: str
    ):

        for lead in self.leads:

            if lead["id"] == lead_id:
                lead["status"] = status

                return {
                    "success": True,
                    "lead": lead
                }

        return {
            "success": False,
            "error": "Lead not found"
        }

    def get_all_leads(self):

        return self.leads