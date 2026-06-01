from fastapi import APIRouter

router = APIRouter(prefix="/api/user", tags=["User"])


@router.get("/me")
def get_user():
    return {"message": "User route active"}