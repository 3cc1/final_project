from fastapi import APIRouter, HTTPException
from typing import List
from app.models.event import Event
from app.services.events_services import (
    get_all_events,
    get_event_by_id,
    add_event
)

router = APIRouter()


@router.get("/events", response_model=List[Event])
def list_events(category: str | None = None):
    return get_all_events(category)


@router.get("/events/{event_id}", response_model=Event)
def event_details(event_id: int):
    event = get_event_by_id(event_id)

    if not event:
        raise HTTPException(status_code=404, detail="Event not found")

    return event


@router.post("/events", response_model=Event)
def create_event(event: Event):
    return add_event(event)