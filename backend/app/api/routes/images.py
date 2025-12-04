from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session
from app.models.category import Category
from app.models.image import ImageAsset
from app.services.image_generator import image_generator

router = APIRouter(prefix="/images", tags=["images"])


@router.post("/{slug}")
async def generate_category_image(slug: str, *, db: AsyncSession = Depends(get_db_session)) -> dict[str, str]:
  result = await db.execute(select(Category).where(Category.slug == slug))
  category = result.scalar_one_or_none()
  if not category:
    raise HTTPException(status_code=404, detail="Category not found")

  prompt = f"Divine art for {category.name}: {category.description or 'Spiritual inspiration'}"
  image_url = await image_generator.generate_image(prompt=prompt, category=category.name)

  image_asset = ImageAsset(category_id=category.id, prompt=prompt, url=image_url)
  db.add(image_asset)
  await db.commit()

  return {"url": image_url}

