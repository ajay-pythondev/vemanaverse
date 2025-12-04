import asyncio

from app.db.session import AsyncSessionLocal
from app.utils.seed import seed_categories


async def main() -> None:
  async with AsyncSessionLocal() as session:
    await seed_categories(session)


if __name__ == "__main__":
  asyncio.run(main())

