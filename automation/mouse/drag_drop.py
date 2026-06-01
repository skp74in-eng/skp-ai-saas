class DragDrop:
    async def validate_drag(self, start, end):
        return {
            "start": start,
            "end": end,
            "status": "validated"
        }

drag_drop = DragDrop()