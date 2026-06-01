import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AdsManager:

    def __init__(self):

        self.ads = {}

    def create_ad(
        self,
        title: str,
        description: str,
        media_url: str,
        campaign_id: str
    ):

        ad_id = str(uuid.uuid4())

        ad = {
            "id": ad_id,
            "title": title,
            "description": description,
            "media_url": media_url,
            "campaign_id": campaign_id,
            "status": "pending",
            "created_at": datetime.utcnow().isoformat()
        }

        self.ads[ad_id] = ad

        logger.info(f"Ad created: {title}")

        return ad

    def publish_ad(self, ad_id: str):

        if ad_id not in self.ads:
            return {
                "success": False,
                "error": "Ad not found"
            }

        self.ads[ad_id]["status"] = "published"

        return {
            "success": True,
            "ad": self.ads[ad_id]
        }

    def delete_ad(self, ad_id: str):

        if ad_id in self.ads:
            del self.ads[ad_id]

        return {
            "success": True
        }

    def get_all_ads(self):

        return list(self.ads.values())