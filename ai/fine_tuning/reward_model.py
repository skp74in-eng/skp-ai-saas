class RewardModel:
    async def calculate_reward(self, response_quality: float):
        return {
            "reward_score": response_quality * 10
        }


reward_model = RewardModel()