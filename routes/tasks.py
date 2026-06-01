from fastapi import APIRouter

router = APIRouter(
    prefix="/api/tasks",
    tags=["Tasks"],
)


@router.get("/")
def get_tasks():

    return {
        "success": True,
        "tasks": [],
    }


@router.post("/create")
def create_task(data: dict):

    return {
        "success": True,
        "task": data,
    }