from typing import Dict, List, Any


class ThreatAnalysis:

    def analyze(
        self,
        threats: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        total = len(threats)

        critical = 0
        high = 0
        medium = 0
        low = 0

        threat_types = {}

        for threat in threats:

            severity = threat.get(
                "severity",
                "low"
            ).lower()

            threat_type = threat.get(
                "type",
                "unknown"
            )

            threat_types[
                threat_type
            ] = (
                threat_types.get(
                    threat_type,
                    0
                ) + 1
            )

            if severity == "critical":
                critical += 1

            elif severity == "high":
                high += 1

            elif severity == "medium":
                medium += 1

            else:
                low += 1

        return {
            "total_threats": total,
            "critical_threats": critical,
            "high_threats": high,
            "medium_threats": medium,
            "low_threats": low,
            "threat_types": threat_types
        }