from fastapi import APIRouter

router = APIRouter()


@router.get("/health") #registers a handler for HTTP GET requests to /health.
def health_check() -> dict[str, str]:
    return {"status": "ok"}