from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class QuoteBase(BaseModel):
  text: str = Field(..., max_length=1000)
  language: str = Field(default="en", pattern="^(en|te)$")
  tone: str | None = None
  author: str | None = None
  category_id: UUID | None = None
  image_url: str | None = None


class QuoteCreate(QuoteBase):
  source: str = "ollama"


class QuoteRead(QuoteBase):
  id: UUID
  category: str | None = None
  created_at: datetime

  class Config:
    from_attributes = True


class QuoteGenerateRequest(BaseModel):
  prompt: str
  deity: str | None = None
  tone: str | None = None
  language: str = "en"

