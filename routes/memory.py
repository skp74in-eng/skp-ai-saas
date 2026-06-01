from fastapi import APIRouter

router = APIRouter(
    prefix="/api/memory",
    tags=["Memory"],
)


@router.get("/")
def get_memory():

    return {
        "success": True,
        "memory": [],
    }


@router.post("/save")
def save_memory(data: dict):

    return {
        "success": True,
        "saved": data,
    }