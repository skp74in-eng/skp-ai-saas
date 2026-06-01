from tally.tally_connector import TallyConnector
import logging

logger = logging.getLogger(__name__)


class BalanceSheet:

    def __init__(self):

        self.connector = TallyConnector()

    def get_balance_sheet(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>Balance Sheet</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)

    def get_profit_and_loss(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>Profit & Loss A/c</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)