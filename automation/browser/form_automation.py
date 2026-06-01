class FormAutomation:
    async def fill_form(self, data: dict):
        return {"status": "submitted", "fields": len(data)}

form_automation = FormAutomation()