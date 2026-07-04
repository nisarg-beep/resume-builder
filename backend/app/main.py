from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from backend.app.api.resume import router as resume_router
from backend.app.api.pages import router as pages_router

app = FastAPI(
    title="Resume Builder",
    version="1.0.0"
)

# ✅ Middleware FIRST
@app.middleware("http")
async def no_cache_middleware(request: Request, call_next):
    response = await call_next(request)
    if request.url.path.startswith("/static"):
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
    return response

# ✅ Static mount SECOND
app.mount(
    "/static",
    StaticFiles(directory="frontend/static"),
    name="static"
)

# ✅ Routers LAST
app.include_router(pages_router)
app.include_router(resume_router)