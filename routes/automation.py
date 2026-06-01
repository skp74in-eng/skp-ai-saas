from fastapi import APIRouter

router = APIRouter(
    prefix="/api/automation",
    tags=["Automation"],
)


@router.get("/")
def get_automations():

    return {
        "success": True,
        "automations": [],
    }


@router.post("/run")
def run_automation(data: dict):

    return {
        "success": True,
        "automation": data,
        "status": "running",
    }