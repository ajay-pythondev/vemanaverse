from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class CategoryBase(BaseModel):
  slug: str
  name: str
  description: str | None = None
  theme: str = "devotional"


class CategoryRead(CategoryBase):
  id: UUID
  created_at: datetime

  class Config:
    from_attributes = True

