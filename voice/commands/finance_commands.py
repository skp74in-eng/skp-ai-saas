class FinanceCommands:
    async def generate_report(self):
        return {
            "report": "finance_report",
            "status": "generated"
        }


finance_commands = FinanceCommands()