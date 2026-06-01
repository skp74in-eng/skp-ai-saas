from fastapi import APIRouter

router = APIRouter(
    prefix="/api/admin",
    tags=["Admin"],
)


@router.get("/dashboard")
def admin_dashboard():

    return {
        "success": True,
        "users": 100,
        "active_sessions": 25,
        "cpu_usage": "40%",
        "memory_usage": "55%",
    }