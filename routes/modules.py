from fastapi import APIRouter

router = APIRouter(
    prefix="/api/modules",
    tags=["Modules"],
)


@router.get("/")
def get_modules():

    return {
        "success": True,
        "modules": [
            "AI",
            "VOICE",
            "AUTOMATION",
            "ANALYTICS",
        ],
    }