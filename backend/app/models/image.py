import uuid

from sqlalchemy import Column, DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import relationship

from app.db.base import Base


class ImageAsset(Base):
  __tablename__ = "images"

  id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
  category_id = Column(String(36), ForeignKey("categories.id", ondelete="SET NULL"), nullable=True)
  quote_id = Column(String(36), ForeignKey("quotes.id", ondelete="SET NULL"), nullable=True)
  prompt = Column(Text, nullable=True)
  url = Column(String(500), nullable=False)
  provider = Column(String(50), nullable=False, default="dalle")
  created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)

  category = relationship("Category")
  quote = relationship("Quote")

