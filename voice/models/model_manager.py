from datetime import datetime


class VoiceModelManager:
    def __init__(self):
        self.loaded_models = {}

    async def register_model(self, name: str, model_obj):
        self.loaded_models[name] = model_obj

        return {
            "model": name,
            "status": "registered",
            "timestamp": datetime.utcnow().isoformat()
        }

    async def load_model(self, name: str):
        model = self.loaded_models.get(name)

        if not model:
            return {
                "model": name,
                "status": "not_found"
            }

        if hasattr(model, "load"):
            return await model.load()

        return {
            "model": name,
            "status": "loaded_without_loader"
        }

    async def list_models(self):
        return {
            "models": list(self.loaded_models.keys()),
            "count": len(self.loaded_models)
        }

    async def run_inference(self, name: str, input_data: str):
        model = self.loaded_models.get(name)

        if not model:
            return {
                "model": name,
                "error": "Model not registered"
            }

        if hasattr(model, "transcribe"):
            return await model.transcribe(input_data)

        if hasattr(model, "synthesize"):
            return await model.synthesize(input_data)

        if hasattr(model, "detect"):
            return await model.detect(input_data)

        return {
            "model": name,
            "input": input_data,
            "status": "no_supported_method_found"
        }


voice_model_manager = VoiceModelManager()