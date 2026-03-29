from pydantic import BaseModel, ConfigDict

from uuid import UUID
from datetime import datetime

# base: column that exist on anywhere
class NoteBase(BaseModel):
    title: str
    content: str | None = None
    summary: str | None = None
    # created_at: datetime | None = None

# create: Things sent from Flutter to backend (POST)
# No ID, because id is created by Database
class NoteCreate(NoteBase):
    pass

# Response from backend to flutter
class Note(NoteBase):
    id: UUID
    created_at: datetime
    
    # Enabling pydantic to read  data from SQLAlchemy object
    model_config = ConfigDict(from_attributes=True)