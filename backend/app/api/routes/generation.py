from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_db_session
from app.models.category import Category
from app.models.quote import Quote
from app.schemas.quote import QuoteGenerateRequest, QuoteRead
from app.services.ollama import ollama_client
from app.services.openai_client import openai_client

router = APIRouter(prefix="/generate", tags=["generation"])


@router.post("/category/{slug}", response_model=list[QuoteRead])
async def generate_category_quotes(slug: str, *, db: AsyncSession = Depends(get_db_session)) -> list[QuoteRead]:
  category = await _ensure_category(db, slug)
  quotes_text = await ollama_client.generate_quotes(category=category.name, language="en", count=10)

  created_quotes: list[QuoteRead] = []
  for text in quotes_text:
    quote = Quote(text=text, category_id=category.id, language="en", source="ollama")
    db.add(quote)
    await db.flush()
    created_quotes.append(
      QuoteRead(
        id=quote.id,
        text=quote.text,
        language=quote.language,
        tone=quote.tone,
        author=quote.author,
        category=category.name,
        category_id=category.id,
        image_url=quote.image_url,
        created_at=quote.created_at
      )
    )

  await db.commit()
  return created_quotes


@router.post("/custom", response_model=QuoteRead)
async def generate_custom_quote(payload: QuoteGenerateRequest, *, db: AsyncSession = Depends(get_db_session)) -> QuoteRead:
  quote_text = await openai_client.create_quote(
    prompt=payload.prompt,
    deity=payload.deity,
    tone=payload.tone,
    language=payload.language
  )

  category_id: UUID | None = None
  if payload.deity:
    category = await _get_category_by_name(db, payload.deity)
    if category:
      category_id = category.id

  quote = Quote(
    text=quote_text,
    language=payload.language,
    tone=payload.tone,
    source="openai",
    category_id=category_id
  )
  db.add(quote)
  await db.commit()
  await db.refresh(quote)

  category_name = None
  if category_id:
    category_name = (await db.get(Category, category_id)).name if category_id else None

  return QuoteRead(
    id=quote.id,
    text=quote.text,
    language=quote.language,
    tone=quote.tone,
    author=quote.author,
    category=category_name,
    category_id=quote.category_id,
    image_url=quote.image_url,
    created_at=quote.created_at
  )


async def _ensure_category(db: AsyncSession, slug: str) -> Category:
  result = await db.execute(select(Category).where(Category.slug == slug))
  category = result.scalar_one_or_none()
  if not category:
    raise HTTPException(status_code=404, detail="Category not found")
  return category


async def _get_category_by_name(db: AsyncSession, name: str) -> Category | None:
  result = await db.execute(select(Category).where(Category.name.ilike(name)))
  return result.scalar_one_or_none()

