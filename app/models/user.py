
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import UUID, String
from sqlalchemy.sql import func

from uuid import UUID, uuid7
from datetime import datetime
from app.db.database import Base

class User(Base):
    id: Mapped[UUID] = mapped_column(UUID(as_uuid=True), 
                                     primary_key=True, 
                                     default=uuid7)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    
    created_at: Mapped[datetime] = mapped_column(default=func.now())