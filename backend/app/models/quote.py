import uuid

from sqlalchemy import Column, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import relationship

from app.db.base import Base


class Quote(Base):
  __tablename__ = "quotes"

  id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
  text = Column(Text, nullable=False)
  language = Column(String(5), nullable=False, default="en")
  tone = Column(String(50), nullable=True)
  author = Column(String(100), nullable=True)
  source = Column(String(50), nullable=False, default="ollama")
  image_url = Column(String(500), nullable=True)
  category_id = Column(String(36), ForeignKey("categories.id", ondelete="SET NULL"), nullable=True)
  created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

  category = relationship("Category", back_populates="quotes")
  created_by_id = Column(String(36), ForeignKey("users.id", ondelete="SET NULL"), nullable=True)
  created_by = relationship("User", back_populates="quotes")

