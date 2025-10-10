# File: src/app/models/schemas.py
from typing import Annotated, Optional, List
from datetime import datetime
from pydantic import (
    BaseModel,
    ConfigDict,
    StringConstraints,
    Field,
    constr,
    conint,
)

NameStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
LocationStr = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]
CapInt = Annotated[int, Field(ge=1)]


# Event
class EventBase(BaseModel):
    name: NameStr
    starts_at: datetime
    ends_at: datetime
    location: LocationStr


class EventCreate(EventBase):
    pass


class Event(EventBase):
    id: int
    model_config = ConfigDict(extra="forbid", from_attributes=True)


# Shift
class ShiftBase(BaseModel):
    starts_at: datetime
    ends_at: datetime
    capacity: CapInt


class ShiftCreate(ShiftBase):
    pass


class Shift(ShiftBase):
    id: int
    event_id: int
    available: Annotated[int, Field(ge=0)]


# Assignment
class Assignment(BaseModel):
    assignment_id: int
    shift_id: int
    user_id: int
    status: str


# Paging
class PagingMeta(BaseModel):
    page: int = 1
    page_size: int = 20
    total: int = 0


class EventList(BaseModel):
    data: List[Event]
    meta: PagingMeta
