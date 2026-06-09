from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class UserOut(BaseModel):
    id: UUID
    username: str
    display_name: str | None = None
    created_at: datetime

    class Config:
        from_attributes = True
