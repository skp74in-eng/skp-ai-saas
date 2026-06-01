import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class ReasoningEngine:

    def analyze(
        self,
        question: str
    ):

        logic = []

        if "why" in question.lower():
            logic.append(
                "Detected causal reasoning."
            )

        if "how" in question.lower():
            logic.append(
                "Detected procedural reasoning."
            )

        if "compare" in question.lower():
            logic.append(
                "Detected comparison reasoning."
            )

        result = {
            "question": question,
            "analysis": logic,
            "timestamp": datetime.utcnow().isoformat()
        }

        logger.info("Reasoning completed")

        return result

    def decision_maker(
        self,
        options: list
    ):

        if not options:
            return None

        selected = options[0]

        return {
            "selected_option": selected,
            "options": options
        }