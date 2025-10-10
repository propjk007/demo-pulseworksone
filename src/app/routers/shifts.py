# File: src/app/routers/shifts.py
from fastapi import APIRouter, Depends, Request, status
from typing import List
from ..models.schemas import ShiftCreate, Shift
from ..utils.errors import problem_response
from ..auth.security import get_current_principal

router = APIRouter(tags=["shifts"])


@router.get("/events/{event_id}/shifts", response_model=List[Shift])
def list_shifts(event_id: int) -> List[Shift]:
    return []


@router.post(
    "/events/{event_id}/shifts",
    response_model=Shift,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(get_current_principal)],
)
def create_shift(event_id: int, payload: ShiftCreate, request: Request) -> Shift:
    if payload.starts_at >= payload.ends_at:
        return problem_response(
            status=status.HTTP_422_UNPROCESSABLE_ENTITY,
            title="Validation error",
            detail="starts_at must be before ends_at",
            request=request,
            extra={
                "violations": [
                    {"field": "starts_at", "message": "must be before ends_at"}
                ]
            },
        )  # type: ignore[return-value]
    return Shift(
        id=1, event_id=event_id, available=payload.capacity, **payload.model_dump()
    )
