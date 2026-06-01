import logging
import requests
from bs4 import BeautifulSoup

logger = logging.getLogger(__name__)


class SiteAudit:

    @staticmethod
    def audit_website(
        url: str
    ):

        try:

            response = requests.get(
                url,
                timeout=30
            )

            soup = BeautifulSoup(
                response.text,
                "html.parser"
            )

            title = soup.title.string if soup.title else ""

            meta_description = soup.find(
                "meta",
                attrs={"name": "description"}
            )

            h1_tags = soup.find_all("h1")

            report = {
                "url": url,
                "status_code": response.status_code,
                "title": title,
                "meta_description": (
                    meta_description["content"]
                    if meta_description
                    else None
                ),
                "h1_count": len(h1_tags)
            }

            logger.info(
                f"Site audit completed for {url}"
            )

            return report

        except Exception as e:

            logger.error(str(e))

            return {
                "success": False,
                "error": str(e)
            }