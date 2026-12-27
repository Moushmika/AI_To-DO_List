from datetime import datetime, timezone
from typing import Optional
from sqlmodel import SQLModel, Field
from sqlalchemy import Column, JSON
from pydantic import EmailStr

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: Optional[int] = Field(
        default=None,
        primary_key=True
    )
    email: EmailStr = Field(
        max_length=255, unique=True, index=True)
    
    password_hash: str

    timezone: str = Field(default="Asia/Kolkata")

    notification_preferences:dict = Field(
        default_factory=dict,
        sa_column=Column(JSON, nullable=False)
    )

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )
