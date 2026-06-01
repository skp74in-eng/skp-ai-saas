from fastapi import APIRouter

router = APIRouter(
    prefix="/api/analytics",
    tags=["Analytics"],
)


@router.get("/overview")
def analytics_overview():

    return {
        "success": True,
        "users": 1000,
        "requests": 50000,
        "api_usage": "stable",
    }