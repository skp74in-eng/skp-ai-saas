from tally.tally_connector import TallyConnector
import logging

logger = logging.getLogger(__name__)


class GSTReport:

    def __init__(self):

        self.connector = TallyConnector()

    def get_gstr1(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>GST Reports</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)

    def get_gstr3b(self):

        xml = """
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Export Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <EXPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>GSTR-3B</REPORTNAME>
                    </REQUESTDESC>
                </EXPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        return self.connector.send_request(xml)