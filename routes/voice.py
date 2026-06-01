from fastapi import APIRouter, UploadFile, File

router = APIRouter(
    prefix="/api/voice",
    tags=["Voice"],
)


@router.post("/upload")
async def upload_voice(
    file: UploadFile = File(...),
):

    return {
        "success": True,
        "filename": file.filename,
        "message": "Voice uploaded successfully",
    }