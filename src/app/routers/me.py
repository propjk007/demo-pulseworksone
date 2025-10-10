# File: src/app/routers/me.py
from typing import Dict, Any
from fastapi import APIRouter, Depends
from ..auth.security import get_current_principal

router = APIRouter(tags=["me"])


@router.get("/me/assignments")
def my_assignments(
    principal: Dict[str, Any] = Depends(get_current_principal),
) -> Dict[str, Any]:
    # Placeholder list to satisfy shape
    return {"data": [], "user": str(principal["sub"])}
