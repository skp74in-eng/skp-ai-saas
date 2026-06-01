import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CampaignManager:

    def __init__(self):

        self.campaigns = {}

    def create_campaign(
        self,
        name: str,
        platform: str,
        budget: float,
        target_audience: dict
    ):

        campaign_id = str(uuid.uuid4())

        campaign = {
            "id": campaign_id,
            "name": name,
            "platform": platform,
            "budget": budget,
            "target_audience": target_audience,
            "status": "draft",
            "created_at": datetime.utcnow().isoformat(),
            "metrics": {
                "clicks": 0,
                "impressions": 0,
                "conversions": 0
            }
        }

        self.campaigns[campaign_id] = campaign

        logger.info(f"Campaign created: {name}")

        return campaign

    def launch_campaign(self, campaign_id: str):

        if campaign_id not in self.campaigns:
            return {
                "success": False,
                "error": "Campaign not found"
            }

        self.campaigns[campaign_id]["status"] = "active"

        return {
            "success": True,
            "campaign": self.campaigns[campaign_id]
        }

    def stop_campaign(self, campaign_id: str):

        if campaign_id not in self.campaigns:
            return {
                "success": False,
                "error": "Campaign not found"
            }

        self.campaigns[campaign_id]["status"] = "stopped"

        return {
            "success": True
        }

    def get_campaign(self, campaign_id: str):

        return self.campaigns.get(campaign_id)

    def list_campaigns(self):

        return list(self.campaigns.values())