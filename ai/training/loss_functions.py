class LossFunctions:
    async def calculate_loss(self, prediction: float, target: float):
        loss = abs(prediction - target)

        return {
            "loss": loss
        }


loss_functions = LossFunctions()