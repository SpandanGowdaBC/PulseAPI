import time
import httpx
from datetime import datetime, timezone

from app.core.config import settings
from app.schemas.monitor import MonitorResult


class MonitoringService:

    @staticmethod
    async def check_api(url: str) -> MonitorResult:
        start = time.perf_counter()

        status_code = None
        status = "down"
        error_type = None
        error_message = None

        try:
            async with httpx.AsyncClient(
                timeout=settings.request_timeout,
                follow_redirects=False
            ) as client:
                response = await client.get(url)

            status_code = response.status_code

            if 200 <= status_code < 300:
                status = "healthy"

            elif 300 <= status_code < 400:
                status = "degraded"
                error_type = "REDIRECT"

            elif 400 <= status_code < 500:
                status = "degraded"
                error_type = "CLIENT_ERROR"

            elif 500 <= status_code < 600:
                error_type = "SERVER_ERROR"

            else:
                error_type = "UNEXPECTED_STATUS"

            if status != "healthy":
                error_message = f"HTTP {status_code}"

        except httpx.TimeoutException:
            error_type = "TIMEOUT"
            error_message = "Request exceeded timeout limit"

        except httpx.ConnectError:
            error_type = "CONNECTION_ERROR"
            error_message = "Unable to connect to target API"

        except httpx.RequestError:
            error_type = "REQUEST_ERROR"
            error_message = "HTTP request failed"

        elapsed = (time.perf_counter() - start) * 1000

        return MonitorResult(
            url=url,
            status=status,
            status_code=status_code,
            response_time_ms=round(elapsed, 2),
            error_type=error_type,
            error_message=error_message,
            checked_at=datetime.now(timezone.utc)
        )
