import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class AIPlanner:

    def __init__(self):

        self.plans = []

    def create_plan(
        self,
        title: str,
        goals: list
    ):

        plan = {
            "plan_id": str(uuid.uuid4()),
            "title": title,
            "goals": goals,
            "status": "active",
            "created_at": datetime.utcnow().isoformat()
        }

        self.plans.append(plan)

        logger.info(f"Plan created: {title}")

        return plan

    def complete_goal(
        self,
        plan_id: str,
        goal: str
    ):

        for plan in self.plans:

            if plan["plan_id"] == plan_id:

                if goal in plan["goals"]:

                    plan["goals"].remove(goal)

                return {
                    "success": True,
                    "plan": plan
                }

        return {
            "success": False,
            "error": "Plan not found"
        }

    def get_plans(self):

        return self.plans