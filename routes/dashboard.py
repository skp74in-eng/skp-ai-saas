from fastapi import APIRouter

router = APIRouter(
    prefix="/api/dashboard",
    tags=["Dashboard"],
)


@router.get("/")
def dashboard():

    return {
        "success": True,
        "system_health": "excellent",
        "ai_status": "online",
        "active_users": 145,
    }