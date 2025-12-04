import uuid

from sqlalchemy import Column, DateTime, String, func
from sqlalchemy.orm import relationship

from app.db.base import Base


class Category(Base):
  __tablename__ = "categories"

  id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
  slug = Column(String(100), unique=True, nullable=False, index=True)
  name = Column(String(150), nullable=False)
  description = Column(String(500), nullable=True)
  theme = Column(String(50), nullable=False, default="devotional")
  created_at = Column(DateTime(timezone=True), server_default=func.now())

  quotes = relationship("Quote", back_populates="category")

