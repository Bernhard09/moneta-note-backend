from pydantic import BaseModel, EmailStr, field_validator
from datetime import datetime

class User(BaseModel):
    id: int
    name: str
    email: EmailStr
    password: str 
    created_at: datetime | None = None
    
    @field_validator('password')
    @classmethod
    def password_must_be_strong(cls, v: str) -> str:
        if len(v) < 8:
            raise ValueError("Password is too short")
        return v