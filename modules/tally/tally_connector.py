import requests
import logging
from xml.etree import ElementTree

logger = logging.getLogger(__name__)


class TallyConnector:

    def __init__(
        self,
        host="http://localhost",
        port=9000
    ):

        self.url = f"{host}:{port}"

    def send_request(
        self,
        xml_data: str
    ):

        headers = {
            "Content-Type": "application/xml"
        }

        try:

            response = requests.post(
                self.url,
                data=xml_data.encode("utf-8"),
                headers=headers,
                timeout=60
            )

            response.raise_for_status()

            logger.info("Tally request successful")

            return response.text

        except Exception as e:

            logger.error(str(e))

            return {
                "success": False,
                "error": str(e)
            }

    def parse_xml(
        self,
        xml_response: str
    ):

        try:

            root = ElementTree.fromstring(xml_response)

            return root

        except Exception as e:

            logger.error(str(e))

            return None