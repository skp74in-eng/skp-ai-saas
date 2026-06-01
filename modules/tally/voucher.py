from tally.tally_connector import TallyConnector
import logging

logger = logging.getLogger(__name__)


class TallyVoucher:

    def __init__(self):

        self.connector = TallyConnector()

    def create_sales_voucher(
        self,
        party_name: str,
        amount: float,
        narration: str = ""
    ):

        xml = f"""
        <ENVELOPE>
            <HEADER>
                <TALLYREQUEST>Import Data</TALLYREQUEST>
            </HEADER>

            <BODY>
                <IMPORTDATA>
                    <REQUESTDESC>
                        <REPORTNAME>Vouchers</REPORTNAME>
                    </REQUESTDESC>

                    <REQUESTDATA>
                        <TALLYMESSAGE>
                            <VOUCHER VCHTYPE="Sales" ACTION="Create">

                                <DATE>20260528</DATE>

                                <NARRATION>
                                    {narration}
                                </NARRATION>

                                <PARTYLEDGERNAME>
                                    {party_name}
                                </PARTYLEDGERNAME>

                                <ALLLEDGERENTRIES.LIST>
                                    <LEDGERNAME>{party_name}</LEDGERNAME>
                                    <ISDEEMEDPOSITIVE>Yes</ISDEEMEDPOSITIVE>
                                    <AMOUNT>-{amount}</AMOUNT>
                                </ALLLEDGERENTRIES.LIST>

                                <ALLLEDGERENTRIES.LIST>
                                    <LEDGERNAME>Sales</LEDGERNAME>
                                    <ISDEEMEDPOSITIVE>No</ISDEEMEDPOSITIVE>
                                    <AMOUNT>{amount}</AMOUNT>
                                </ALLLEDGERENTRIES.LIST>

                            </VOUCHER>
                        </TALLYMESSAGE>
                    </REQUESTDATA>

                </IMPORTDATA>
            </BODY>
        </ENVELOPE>
        """

        response = self.connector.send_request(xml)

        return response