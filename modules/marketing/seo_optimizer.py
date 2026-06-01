import re
import logging

logger = logging.getLogger(__name__)


class SEOOptimizer:

    @staticmethod
    def keyword_density(
        content: str,
        keyword: str
    ):

        words = content.lower().split()

        keyword_count = words.count(keyword.lower())

        total_words = len(words)

        if total_words == 0:
            return 0

        density = (keyword_count / total_words) * 100

        return round(density, 2)

    @staticmethod
    def generate_meta_description(
        content: str,
        limit: int = 160
    ):

        clean_text = re.sub(r"\s+", " ", content)

        return clean_text[:limit]

    @staticmethod
    def seo_score(content: str):

        score = 100

        if len(content) < 300:
            score -= 20

        if "<h1>" not in content.lower():
            score -= 10

        if "<meta" not in content.lower():
            score -= 10

        logger.info(f"SEO Score: {score}")

        return max(score, 0)