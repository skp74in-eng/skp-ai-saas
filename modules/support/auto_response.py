import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AutoResponseSystem:

    def __init__(self):

        self.templates = {
            "welcome": "Welcome to SKP AI Support Team 👋",
            "ticket_created": "Your support ticket has been created successfully.",
            "ticket_closed": "Your issue has been resolved successfully.",
            "pending": "Our support team is currently reviewing your request."
        }

    def generate_response(
        self,
        template_name: str
    ):

        response = self.templates.get(
            template_name,
            "Default Support Response"
        )

        logger.info(
            f"Auto response generated: {template_name}"
        )

        return {
            "message": response,
            "timestamp": datetime.utcnow().isoformat()
        }

    def add_template(
        self,
        template_name: str,
        message: str
    ):

        self.templates[template_name] = message

        return {
            "success": True
        }