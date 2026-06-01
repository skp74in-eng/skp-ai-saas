from fastapi import APIRouter
import psutil

router = APIRouter(
    prefix="/api/monitoring",
    tags=["Monitoring"],
)


@router.get("/system")
def system_monitor():

    return {
        "cpu": psutil.cpu_percent(),
        "memory": psutil.virtual_memory().percent,
        "disk": psutil.disk_usage("/").percent,
    }