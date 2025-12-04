from __future__ import annotations

import asyncio
import logging
from typing import Iterable

from apscheduler.schedulers.asyncio import AsyncIOScheduler

from app.core.config import settings
from app.db.session import AsyncSessionLocal
from app.models.category import Category
from app.services.ollama import ollama_client


logger = logging.getLogger(__name__)


class QuoteScheduler:
  def __init__(self) -> None:
    self._scheduler = AsyncIOScheduler(timezone=settings.scheduler_timezone)

  def start(self) -> None:
    if self._scheduler.running:
      return
    self._scheduler.add_job(self.run_daily_refresh, "cron", hour=5, minute=30)
    self._scheduler.start()
    logger.info("Scheduler started", extra={"timezone": settings.scheduler_timezone})

  async def run_daily_refresh(self) -> None:
    logger.info("Starting daily category refresh")
    async with AsyncSessionLocal() as session:
      categories = await session.execute(Category.__table__.select())
      rows: Iterable[dict] = categories.mappings().all()
      for row in rows:
        await self._generate_for_category(row["name"], row["id"], session)
      await session.commit()
    logger.info("Completed daily category refresh")

  async def _generate_for_category(self, name: str, category_id, session) -> None:  # type: ignore[no-untyped-def]
    new_quotes = await ollama_client.generate_quotes(category=name, language="en", count=5)
    for quote_text in new_quotes:
      session.add(
        # lazy import to avoid cycle
        __import__("app.models.quote", fromlist=["Quote"]).Quote(  # type: ignore[attr-defined]
          text=quote_text,
          category_id=category_id,
          language="en",
          source="ollama"
        )
      )


scheduler = QuoteScheduler()


def start_scheduler() -> None:
  loop = asyncio.get_event_loop()
  if loop.is_running():
    loop.create_task(_async_start())
  else:
    loop.run_until_complete(_async_start())


async def _async_start() -> None:
  scheduler.start()

