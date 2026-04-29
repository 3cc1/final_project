from app.models.event import Event

events = [
    Event(
        id=1,
        title="SGA General Assembly",
        description="Open meeting to discuss upcoming capus initiatives.",
        category="Student Government",
        location="Field 212",
        startTime="04-24-2026 11:00am",
        endTime="04-24-2026 12:00pm",
        organizer="SGA",
        tags=["meeting", "open"]
    ),
    Event(
        id=2,
        title="Honors Convocation",
        description="Recognizing students accademic achievements.",
        category="Awards Ceremony",
        location="Taylor Lecture Hall",
        startTime="04-26-2026 1:00pm",
        endTime="04-26-2026 2:00pm",
        organizer="Icces Crocker",
        tags=["academics", "ceremony"]
    ),
    Event(
        id=3,
        title="Pizza Party",
        description="A party to celebrate the end of the semester.",
        category="Celebration",
        location="Robert's Center 313",
        startTime="04-30-2026 12:30pm",
        endTime="04-30-2026 2:00pm",
        organizer="Bill",
        tags=["open"]
    ),
]