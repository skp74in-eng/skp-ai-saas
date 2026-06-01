import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ShippingManager:

    def __init__(self):

        self.shipments = []

    def create_shipment(
        self,
        order_id: str,
        address: str,
        courier: str
    ):

        shipment = {
            "shipment_id": str(uuid.uuid4()),
            "order_id": order_id,
            "address": address,
            "courier": courier,
            "status": "processing",
            "created_at": datetime.utcnow().isoformat()
        }

        self.shipments.append(shipment)

        logger.info(
            f"Shipment created for order {order_id}"
        )

        return shipment

    def update_status(
        self,
        shipment_id: str,
        status: str
    ):

        for shipment in self.shipments:

            if shipment["shipment_id"] == shipment_id:

                shipment["status"] = status

                return {
                    "success": True,
                    "shipment": shipment
                }

        return {
            "success": False,
            "error": "Shipment not found"
        }

    def get_shipments(self):

        return self.shipments