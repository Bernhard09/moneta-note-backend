from pydantic import BaseModel

from datetime import datetime

class Note(BaseModel):
    id: str
    title: str
    content: str | None = None
    summary: str | None = None
    # created_at: datetime | None = None