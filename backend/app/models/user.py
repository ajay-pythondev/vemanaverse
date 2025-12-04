import uuid

from sqlalchemy import Column, DateTime, String, func
from sqlalchemy.orm import relationship

from app.db.base import Base


class User(Base):
  __tablename__ = "users"

  id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
  email = Column(String(255), unique=True, nullable=True)
  display_name = Column(String(120), nullable=True)
  auth_provider = Column(String(50), nullable=False, default="clerk")
  created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

  quotes = relationship("Quote", back_populates="created_by")

