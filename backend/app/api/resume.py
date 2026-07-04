from pathlib import Path

from fastapi import APIRouter
from fastapi.responses import FileResponse

from backend.app.schemas.resume_request import ResumeRequest
from backend.app.services.resume_service import ResumeService


router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)


@router.post("/")
def generate_resume(
    request_data: ResumeRequest
):

    return ResumeService.generate_resume(
        request_data
    )


@router.get(
    "/download/{file_name}"
)
def download_resume(
    file_name: str
):

    file_path = (
        Path(
            "backend/generated/pdf"
        )
        / file_name
    )

    return FileResponse(
        path=str(file_path),
        media_type="application/pdf",
        filename=file_name
    )