class DataMasking:
    async def mask(self, field: str):
        return {
            "field": field,
            "status": "masked"
        }

data_masking = DataMasking()