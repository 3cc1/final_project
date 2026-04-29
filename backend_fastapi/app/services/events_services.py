from typing import List, Optional
from app.db.events_data import events
from app.models.event import Event


def get_all_events(category: Optional[str] = None) -> List[Event]:
    if category:
        return [
            e for e in events
            if e.category.lower() == category.lower()
        ]
    return events


def get_event_by_id(event_id: int) -> Optional[Event]:
    for event in events:
        if event.id == event_id:
            return event
    return None


def add_event(event: Event) -> Event:
    events.append(event)
    return event