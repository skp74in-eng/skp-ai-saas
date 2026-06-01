from typing import List, Dict


class KeywordAnalyzer:

    def analyze(
        self,
        keywords: List[Dict]
    ) -> Dict:

        total_keywords = len(keywords)

        ranking_keywords = 0
        top_10_keywords = 0
        top_3_keywords = 0

        keyword_positions = []

        for keyword in keywords:

            position = int(
                keyword.get("position", 100)
            )

            keyword_positions.append(position)

            if position <= 100:
                ranking_keywords += 1

            if position <= 10:
                top_10_keywords += 1

            if position <= 3:
                top_3_keywords += 1

        average_position = (
            sum(keyword_positions) / len(keyword_positions)
            if keyword_positions else 0
        )

        return {
            "total_keywords": total_keywords,
            "ranking_keywords": ranking_keywords,
            "top_10_keywords": top_10_keywords,
            "top_3_keywords": top_3_keywords,
            "average_position": round(
                average_position,
                2
            )
        }