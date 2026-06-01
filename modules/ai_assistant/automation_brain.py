import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AutomationBrain:

    def __init__(self):

        self.workflows = []

    def create_workflow(
        self,
        name: str,
        triggers: list,
        actions: list
    ):

        workflow = {
            "name": name,
            "triggers": triggers,
            "actions": actions,
            "status": "active",
            "created_at": datetime.utcnow().isoformat()
        }

        self.workflows.append(workflow)

        logger.info(
            f"Workflow created: {name}"
        )

        return workflow

    def run_workflow(
        self,
        workflow_name: str
    ):

        for workflow in self.workflows:

            if workflow["name"] == workflow_name:

                logger.info(
                    f"Workflow executed: {workflow_name}"
                )

                return {
                    "success": True,
                    "workflow": workflow
                }

        return {
            "success": False,
            "error": "Workflow not found"
        }

    def get_workflows(self):

        return self.workflows