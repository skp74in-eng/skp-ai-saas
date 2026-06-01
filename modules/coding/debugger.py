import traceback
import logging

logger = logging.getLogger(__name__)


class Debugger:

    @staticmethod
    def analyze_exception(exception: Exception):

        error_trace = traceback.format_exc()

        logger.error(error_trace)

        return {
            "error": str(exception),
            "traceback": error_trace
        }

    @staticmethod
    def detect_common_issues(code: str):

        issues = []

        if "print(" in code:
            issues.append(
                "Debug print statements found."
            )

        if "password =" in code:
            issues.append(
                "Hardcoded password detected."
            )

        if "except:" in code:
            issues.append(
                "Generic exception handling detected."
            )

        return {
            "issues": issues,
            "issue_count": len(issues)
        }