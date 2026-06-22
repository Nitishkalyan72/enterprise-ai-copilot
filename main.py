from fastapi import FastAPI

from api.v1.health import router as health_router
from core.config import settings

app = FastAPI(
    title=settings.APP_NAME,
    version="1.0.0"
)

app.include_router(
    health_router,
    prefix="/health",
    tags=["Health"]
)


@app.get("/")
def root():
    return {
        "message": "Enterprise AI Copilot Running"
    }