from fastapi import FastAPI
from app.core.config import settings
from app.api.health import router as health_router

app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=(
        "API monitoring, performance tracking "
        "and automated incident detection platform."
    )
)

app.include_router(
    health_router,
    prefix="/api/v1"
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "message": "Welcome to PulseAPI",
        "documentation": "/docs",
        "health": "/api/v1/health"
    }
from app.api.monitor import router as monitor_router

app.include_router(monitor_router, prefix="/api/v1")
