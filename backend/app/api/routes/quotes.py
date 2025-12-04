from typing import Sequence

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session
from app.models.category import Category
from app.models.quote import Quote
from app.schemas.quote import QuoteCreate, QuoteRead

router = APIRouter(prefix="/quotes", tags=["quotes"])


def _serialize(quotes: Sequence[tuple[Quote, Category | None]]) -> list[QuoteRead]:
  items: list[QuoteRead] = []
  for quote, category in quotes:
    items.append(
      QuoteRead(
        id=quote.id,
        text=quote.text,
        language=quote.language,
        tone=quote.tone,
        author=quote.author,
        category=category.name if category else None,
        category_id=quote.category_id,
        image_url=quote.image_url,
        created_at=quote.created_at
      )
    )
  return items


@router.get("", response_model=list[QuoteRead], summary="List quotes")
async def list_quotes(
  *,
  db: AsyncSession = Depends(get_db_session),
  category: str | None = Query(default=None),
  language: str | None = Query(default=None)
) -> list[QuoteRead]:
  stmt = select(Quote, Category).join(Category, Quote.category_id == Category.id, isouter=True)

  if category:
    stmt = stmt.where(Category.slug == category)
  if language:
    stmt = stmt.where(Quote.language == language)

  result = await db.execute(stmt.order_by(Quote.created_at.desc()))
  return _serialize(result.all())


@router.get("/featured", response_model=QuoteRead | None, summary="Featured quote")
async def featured_quote(db: AsyncSession = Depends(get_db_session)) -> QuoteRead | None:
  stmt = select(Quote, Category).join(Category, Quote.category_id == Category.id, isouter=True).order_by(Quote.created_at.desc())
  result = await db.execute(stmt.limit(1))
  rows = result.all()
  if not rows:
    return None
  return _serialize(rows)[0]


@router.post("", response_model=QuoteRead, status_code=201)
async def create_quote(*, db: AsyncSession = Depends(get_db_session), payload: QuoteCreate) -> QuoteRead:
  quote = Quote(
    text=payload.text,
    language=payload.language,
    tone=payload.tone,
    author=payload.author,
    category_id=payload.category_id,
    image_url=payload.image_url,
    source=payload.source
  )
  db.add(quote)
  await db.commit()
  await db.refresh(quote)

  category = None
  if quote.category_id:
    category = await db.get(Category, quote.category_id)

  return _serialize([(quote, category)])[0]


@router.get("/{quote_id}", response_model=QuoteRead)
async def get_quote(quote_id: str, db: AsyncSession = Depends(get_db_session)) -> QuoteRead:
  quote = await db.get(Quote, quote_id)
  if not quote:
    raise HTTPException(status_code=404, detail="Quote not found")
  category = None
  if quote.category_id:
    category = await db.get(Category, quote.category_id)
  return _serialize([(quote, category)])[0]

