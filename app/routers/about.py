from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, Response
from fastapi.templating import Jinja2Templates


router = APIRouter(prefix="/about", tags=["about"])
templates = Jinja2Templates(directory="templates")


@router.get("", response_class=HTMLResponse, name="about")
async def list_about(request: Request) -> Response:
    return templates.TemplateResponse(
        request=request,
        name="about/index.html",
    )