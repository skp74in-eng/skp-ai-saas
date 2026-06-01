from tally.tally_connector import TallyConnector
import logging

logger = logging.getLogger(__name__)


class InventoryManager:

    def __init__(self):

        self.connector = TallyConnector()

    def get_stock_summary(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>Stock Summary</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)

    def create_stock_item(
        self,
        item_name: str,
        unit: str
    ):

        xml = f"""
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Import Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <IMPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>All Masters</REPORTNAME>
                    </REQUESTDESC>

                    <REQUESTDATA>
                        <TALLYMESSAGE>
                            <STOCKITEM ACTION="Create">

                                <NAME>{item_name}</NAME>

                                <BASEUNITS>{unit}</BASEUNITS>

                            </STOCKITEM>
                        </TALLYMESSAGE>
                    </REQUESTDATA>

                </IMPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)