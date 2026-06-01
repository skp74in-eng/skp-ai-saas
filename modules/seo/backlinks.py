import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class BacklinkManager:

    def __init__(self):

        self.backlinks = []

    def add_backlink(
        self,
        source_url: str,
        target_url: str,
        domain_authority: int
    ):

        backlink = {
            "id": str(uuid.uuid4()),
            "source_url": source_url,
            "target_url": target_url,
            "domain_authority": domain_authority,
            "created_at": datetime.utcnow().isoformat()
        }

        self.backlinks.append(backlink)

        logger.info(
            f"Backlink added from {source_url}"
        )

        return backlink

    def get_backlinks(self):

        return self.backlinks

    def average_domain_authority(self):

        if not self.backlinks:
            return 0

        total = sum(
            link["domain_authority"]
            for link in self.backlinks
        )

        return round(
            total / len(self.backlinks),
            2
        )