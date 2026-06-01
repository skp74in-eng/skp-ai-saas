from tally.tally_connector import TallyConnector
import logging

logger = logging.getLogger(__name__)


class TallyReports:

    def __init__(self):

        self.connector = TallyConnector()

    def get_daybook(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>Day Book</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)

    def get_trial_balance(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>Trial Balance</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)