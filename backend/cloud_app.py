from pathlib import Path

from starlette.applications import Starlette
from starlette.responses import FileResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles

from backend.main import app as api_app


ROOT = Path(__file__).resolve().parents[1]

DIST_DIR = ROOT / "frontend" / "dist"


async def homepage(request):

    return FileResponse(DIST_DIR / "index.html")


async def favicon(request):

    return FileResponse(DIST_DIR / "favicon.svg")


app = Starlette(
    routes=[
        Route("/", homepage),
        Route("/favicon.svg", favicon),
        Mount(
            "/assets",
            app=StaticFiles(
                directory=DIST_DIR / "assets"
            ),
        ),
        Mount("/", app=api_app),
    ]
)