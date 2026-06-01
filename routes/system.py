from fastapi import APIRouter
import platform
import psutil

router = APIRouter(
    prefix="/api/system",
    tags=["System"],
)


@router.get("/info")
def system_info():

    return {
        "platform": platform.system(),
        "platform_version": platform.version(),
        "cpu_count": psutil.cpu_count(),
        "memory": str(
            round(
                psutil.virtual_memory().total
                / (1024 ** 3),
                2,
            )
        )
        + " GB",
    }


@router.get("/health")
def health_check():

    return {
        "status": "healthy",
    }