from datetime import datetime
from typing import Optional
from pydantic import BaseModel, HttpUrl


class MonitorRequest(BaseModel):
    url: HttpUrl


class MonitorResult(BaseModel):
    url: str
    status: str
    status_code: Optional[int] = None
    response_time_ms: float
    error_type: Optional[str] = None
    error_message: Optional[str] = None
    checked_at: datetime
