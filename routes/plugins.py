from fastapi import APIRouter

router = APIRouter(
    prefix="/api/plugins",
    tags=["Plugins"],
)


@router.get("/")
def get_plugins():

    return {
        "success": True,
        "plugins": [
            "voice-assistant",
            "memory-engine",
            "analytics-system",
        ],
    }