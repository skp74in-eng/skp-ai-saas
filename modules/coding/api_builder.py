import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class APIBuilder:

    @staticmethod
    def generate_crud_api(
        model_name: str
    ):

        lower = model_name.lower()

        api_code = f"""
from fastapi import APIRouter

router = APIRouter()

@router.get("/{lower}")
async def get_all_{lower}():
    return []

@router.get("/{lower}/{{item_id}}")
async def get_{lower}(item_id: int):
    return {{"id": item_id}}

@router.post("/{lower}")
async def create_{lower}(payload: dict):
    return payload

@router.put("/{lower}/{{item_id}}")
async def update_{lower}(item_id: int, payload: dict):
    return payload

@router.delete("/{lower}/{{item_id}}")
async def delete_{lower}(item_id: int):
    return {{"success": True}}
"""

        logger.info(f"CRUD API generated: {model_name}")

        return {
            "model": model_name,
            "generated_at": datetime.utcnow().isoformat(),
            "code": api_code
        }