from typing import List, Dict


class BacklinkTracker:

    def analyze(
        self,
        backlinks: List[Dict]
    ) -> Dict:

        total_backlinks = len(backlinks)

        quality_backlinks = 0
        toxic_backlinks = 0

        domain_authority_sum = 0

        for backlink in backlinks:

            da = backlink.get(
                "domain_authority",
                0
            )

            domain_authority_sum += da

            if da >= 40:
                quality_backlinks += 1

            if da < 10:
                toxic_backlinks += 1

        average_da = (
            domain_authority_sum /
            total_backlinks
            if total_backlinks else 0
        )

        return {
            "total_backlinks": total_backlinks,
            "quality_backlinks": quality_backlinks,
            "toxic_backlinks": toxic_backlinks,
            "average_domain_authority": round(
                average_da,
                2
            )
        }