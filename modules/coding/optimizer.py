import re
import logging

logger = logging.getLogger(__name__)


class CodeOptimizer:

    @staticmethod
    def remove_extra_spaces(code: str):

        optimized = re.sub(
            r"[ \t]+",
            " ",
            code
        )

        return optimized

    @staticmethod
    def remove_empty_lines(code: str):

        lines = [
            line for line in code.splitlines()
            if line.strip()
        ]

        return "\n".join(lines)

    @staticmethod
    def optimize_python_code(code: str):

        code = CodeOptimizer.remove_extra_spaces(code)

        code = CodeOptimizer.remove_empty_lines(code)

        logger.info("Python code optimized")

        return code