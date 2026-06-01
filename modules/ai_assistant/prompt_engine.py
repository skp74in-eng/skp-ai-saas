import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PromptEngine:

    def __init__(self):

        self.templates = {}

    def add_template(
        self,
        name: str,
        template: str
    ):

        self.templates[name] = template

        logger.info(
            f"Prompt template added: {name}"
        )

        return {
            "success": True
        }

    def generate_prompt(
        self,
        template_name: str,
        variables: dict
    ):

        if template_name not in self.templates:

            return {
                "success": False,
                "error": "Template not found"
            }

        prompt = self.templates[
            template_name
        ].format(**variables)

        return {
            "prompt": prompt,
            "generated_at": datetime.utcnow().isoformat()
        }

    def get_templates(self):

        return self.templates