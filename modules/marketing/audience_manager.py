import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AudienceManager:

    def __init__(self):

        self.audiences = {}

    def create_audience(
        self,
        name: str,
        filters: dict
    ):

        audience_id = str(uuid.uuid4())

        audience = {
            "id": audience_id,
            "name": name,
            "filters": filters,
            "members": [],
            "created_at": datetime.utcnow().isoformat()
        }

        self.audiences[audience_id] = audience

        logger.info(f"Audience created: {name}")

        return audience

    def add_member(
        self,
        audience_id: str,
        member: dict
    ):

        if audience_id not in self.audiences:
            return {
                "success": False,
                "error": "Audience not found"
            }

        self.audiences[audience_id]["members"].append(member)

        return {
            "success": True
        }

    def get_audience(
        self,
        audience_id: str
    ):

        return self.audiences.get(audience_id)

    def list_audiences(self):

        return list(self.audiences.values())