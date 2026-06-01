import re
import logging

logger = logging.getLogger(__name__)


class ContentOptimizer:

    @staticmethod
    def optimize_title(
        title: str
    ):

        if len(title) > 60:
            title = title[:57] + "..."

        return title

    @staticmethod
    def optimize_meta_description(
        description: str
    ):

        if len(description) > 160:
            description = description[:157] + "..."

        return description

    @staticmethod
    def readability_score(
        content: str
    ):

        sentences = re.split(
            r"[.!?]",
            content
        )

        words = content.split()

        if len(sentences) == 0:
            return 0

        score = len(words) / len(sentences)

        return round(score, 2)

    @staticmethod
    def check_heading_structure(
        html_content: str
    ):

        headings = re.findall(
            r"<h[1-6]>",
            html_content.lower()
        )

        return {
            "heading_count": len(headings),
            "headings": headings
        }