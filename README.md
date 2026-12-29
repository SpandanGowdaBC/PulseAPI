# PulseAPI

Asynchronous API Monitoring and Incident Detection Platform.

**Status: Active Development | Milestone 01**

## Overview

PulseAPI is a Python backend engineering project focused on API reliability, observability, performance monitoring and failure detection.

## Implemented Features

- Modular FastAPI backend architecture
- Asynchronous HTTP requests using HTTPX
- API health checks and latency measurement
- HTTP status and error classification
- Pydantic request and response validation
- Environment-based configuration
- HTTPS domain allowlisting
- Interactive Swagger API documentation

## Architecture

Client / Swagger UI
    -> FastAPI REST Endpoint
    -> URL Validation
    -> Asynchronous Monitoring Engine
    -> External API
    -> Response Classification
    -> Structured JSON Response

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API framework |
| HTTPX | Asynchronous HTTP client |
| Pydantic | Data validation |
| Uvicorn | ASGI server |

## Getting Started

```bash
git clone https://github.com/SpandanGowdaBC/PulseAPI.git
cd PulseAPI
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
python -m uvicorn app.main:app --reload
```

Swagger UI: http://127.0.0.1:8000/docs

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Application information |
| GET | /api/v1/health | Health check |
| POST | /api/v1/monitor/check | Monitor external API |

## Example Request

```json
{
  "url": "https://jsonplaceholder.typicode.com/posts/1"
}
```

## Verified Manual Test Results

| Scenario | HTTP Status | Classification |
|---|---|---|
| Successful request | 200 | Healthy |
| Resource not found | 404 | Degraded |
| Internal server error | 500 | Down |
| Service unavailable | 503 | Down |
| Unapproved URL | 400 | Rejected |

Timeout handling is implemented but awaits verification.

The monitoring operation can return HTTP 200 even when the monitored service returns an error.

## Security

Approved HTTPS domains and disabled automatic redirects help reduce SSRF risks. Additional production security measures are planned.

## Development Roadmap

- [x] FastAPI foundation
- [x] Asynchronous monitoring engine
- [x] HTTP error classification
- [x] Basic URL validation
- [ ] Concurrent API monitoring
- [ ] Automatic retries and exponential backoff
- [ ] Scheduled health checks
- [ ] Incident detection and recovery
- [ ] PostgreSQL persistence
- [ ] Interactive monitoring dashboard
- [ ] Automated testing
- [ ] Docker and CI/CD

## Author

Spandan Gowda B C

GitHub: https://github.com/SpandanGowdaBC

Building in public, one engineering milestone at a time.
