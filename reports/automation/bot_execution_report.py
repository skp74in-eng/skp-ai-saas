from datetime import datetime
from typing import Dict, List, Any


class BotExecutionReport:

    def generate_report(
        self,
        executions: List[Dict[str, Any]]
    ) -> Dict[str, Any]:

        total = len(executions)

        success = 0
        failed = 0

        execution_time = 0

        bot_stats = {}

        for item in executions:

            bot_name = item.get(
                "bot_name",
                "unknown"
            )

            status = item.get(
                "status",
                "failed"
            )

            runtime = float(
                item.get(
                    "runtime",
                    0
                )
            )

            execution_time += runtime

            if status == "success":
                success += 1
            else:
                failed += 1

            if bot_name not in bot_stats:
                bot_stats[bot_name] = 0

            bot_stats[bot_name] += 1

        success_rate = (
            (success / total) * 100
            if total else 0
        )

        return {
            "generated_at":
                datetime.utcnow().isoformat(),

            "total_executions":
                total,

            "successful":
                success,

            "failed":
                failed,

            "success_rate":
                round(success_rate, 2),

            "total_runtime":
                round(execution_time, 2),

            "average_runtime":
                round(
                    execution_time / total,
                    2
                ) if total else 0,

            "bot_usage":
                bot_stats
        }