from pydantic import BaseModel
from typing import List, Optional

class Event(BaseModel):
    id: int
    title: str
    description: str
    category: str
    location: str
    startTime: str
    endTime: str
    organizer: str
    tags: List[str] = []