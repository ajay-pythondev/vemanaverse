from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
  """Base ORM model."""


# Import models for Alembic discovery
from app.models.quote import Quote  # noqa: F401, E402
from app.models.category import Category  # noqa: F401, E402
from app.models.user import User  # noqa: F401, E402
from app.models.image import ImageAsset  # noqa: F401, E402

