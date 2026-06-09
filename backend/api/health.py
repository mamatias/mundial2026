from fastapi import APIRouter

router = APIRouter()


@router.get("/healthz")
def health_check() -> dict:
    return {"status": "ok"}
