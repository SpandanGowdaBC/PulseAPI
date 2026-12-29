from fastapi import APIRouter, HTTPException

from app.schemas.monitor import MonitorRequest, MonitorResult
from app.services.monitor import MonitoringService

router = APIRouter(tags=["Monitoring"])

ALLOWED_HOSTS = {
    "jsonplaceholder.typicode.com",
    "httpbin.org"
}


@router.post("/monitor/check", response_model=MonitorResult)
async def check_api(request: MonitorRequest):

    if (
        request.url.scheme != "https"
        or request.url.host not in ALLOWED_HOSTS
        or request.url.port not in (None, 443)
        or request.url.username is not None
        or request.url.password is not None
    ):
        raise HTTPException(
            status_code=400,
            detail="Only approved HTTPS test APIs are allowed"
        )

    return await MonitoringService.check_api(str(request.url))
