from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models.category import Category

BASE_CATEGORIES = [
    {"slug": "shiva", "name": "Shiva", "description": "Stillness, cosmic dance, transformative fire", "theme": "devotional"},
    {"slug": "love", "name": "Love", "description": "Devotional compassion and soul-deep bonds", "theme": "life"},
    {"slug": "truth", "name": "Truth", "description": "The path of authenticity and wisdom", "theme": "philosophical"}
]

async def seed_categories(session: AsyncSession) -> None:
    inserted_count = 0
    for cat_data in BASE_CATEGORIES:
        # Check if exists by slug
        exists = await session.execute(
            select(Category).where(Category.slug == cat_data["slug"])
        )
        existing = exists.scalar_one_or_none()
        
        if existing:
            # Optional: Update if needed (merge-like)
            for key, value in cat_data.items():
                setattr(existing, key, value)
        else:
            # Insert new
            new_cat = Category(**cat_data)
            session.add(new_cat)
            inserted_count += 1
    
    await session.commit()
    print(f"Seeded {inserted_count} new categories (updated duplicates)")
