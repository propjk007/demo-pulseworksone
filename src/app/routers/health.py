# File: src/app/routers/health.py
from typing import Dict
from fastapi import APIRouter

router = APIRouter(tags=["health"])


@router.get("/healthz")
def healthz() -> Dict[str, str]:
    return {"status": "ok"}
