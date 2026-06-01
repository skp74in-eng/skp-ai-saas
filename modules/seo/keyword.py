import re
import logging
from collections import Counter

logger = logging.getLogger(__name__)


class KeywordAnalyzer:

    @staticmethod
    def extract_keywords(
        content: str,
        limit: int = 10
    ):

        words = re.findall(
            r"\b[a-zA-Z]{4,}\b",
            content.lower()
        )

        common_words = {
            "this",
            "that",
            "with",
            "have",
            "from",
            "your",
            "about"
        }

        filtered = [
            word for word in words
            if word not in common_words
        ]

        keyword_counts = Counter(filtered)

        keywords = keyword_counts.most_common(limit)

        logger.info("Keywords extracted")

        return keywords

    @staticmethod
    def keyword_density(
        content: str,
        keyword: str
    ):

        words = content.lower().split()

        keyword_count = words.count(
            keyword.lower()
        )

        if len(words) == 0:
            return 0

        density = (
            keyword_count / len(words)
        ) * 100

        return round(density, 2)