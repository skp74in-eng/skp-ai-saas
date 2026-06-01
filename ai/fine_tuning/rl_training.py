from datetime import datetime


class RLTraining:
    async def start_rl_training(self, agent_name: str):
        return {
            "agent": agent_name,
            "status": "rl_training_started",
            "timestamp": datetime.utcnow().isoformat()
        }


rl_training = RLTraining()