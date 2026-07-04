from fastapi import APIRouter
from fastapi import Request

from fastapi.templating import Jinja2Templates

router = APIRouter()

templates = Jinja2Templates(
    directory="frontend/templates"
)


@router.get("/")
def home(
    request: Request
):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@router.get("/preview")
def preview(
    request: Request
):
    return templates.TemplateResponse(
        request=request,
        name="preview.html"
    )