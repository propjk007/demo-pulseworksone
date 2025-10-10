# File: src/app/routers/events.py
from fastapi import APIRouter, Depends, Request, status
from typing import List
from ..models.schemas import EventCreate, Event, EventList, PagingMeta
from ..utils.errors import problem_response
from ..auth.security import get_current_principal

router = APIRouter(tags=["events"])


@router.get("/events", response_model=EventList)
def list_events(page: int = 1, page_size: int = 20) -> EventList:
    # Placeholder implementation to satisfy OpenAPI and smoke tests
    return EventList(data=[], meta=PagingMeta(page=page, page_size=page_size, total=0))


@router.post(
    "/events",
    response_model=Event,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(get_current_principal)],
)
def create_event(payload: EventCreate, request: Request) -> Event:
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
    # Placeholder: return echo resource with fake id
    return Event(id=1, **payload.model_dump())
