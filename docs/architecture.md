# VemanaVerse Architecture

## Overview

- **Frontend** (`frontend/`): Next.js App Router UI with Tailwind, Framer Motion, and data fetching hooks to the API.
- **Backend** (`backend/`): FastAPI service exposing REST endpoints for quotes, generation, and image synthesis.
- **Database**: SQLite (local dev) managed via SQLAlchemy ORM and Alembic migrations; schema designed to migrate to PostgreSQL later.
- **AI Providers**:
  - Ollama (local) for scheduled and on-demand category quote batches.
  - OpenAI Chat Completions for bespoke user quotes.
  - OpenAI Images (or replace with Stable Diffusion) for deity/category artwork.
- **Schedulers**: APScheduler configured to refresh categories daily.

## Data Flow

1. **Automated pipeline** (`cron → FastAPI task → Ollama`)
   - Scheduler triggers `QuoteScheduler.run_daily_refresh()`.
   - Ollama generates 5–10 quotes per category.
   - Quotes persisted to `quotes` table and exposed through `/api/v1/quotes`.

2. **User-generated flow** (`UI → FastAPI → OpenAI`)
   - Frontend submits `/api/v1/generate/custom` with prompt, deity, tone, language.
   - FastAPI invokes OpenAI client, stores result, returns structured `QuoteRead` payload.

3. **Image generation** (`UI/admin → FastAPI → DALL·E`)
   - Endpoint `/api/v1/images/{slug}` transforms category metadata into an image prompt.
   - Generated URL optionally stored in `images` table and returned to client.

### API Surface

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/health` | `GET` | Liveness probe |
| `/api/v1/quotes` | `GET` | Paginate/filter quotes |
| `/api/v1/quotes/featured` | `GET` | Latest featured quote |
| `/api/v1/quotes` | `POST` | Admin/manual quote insert |
| `/api/v1/generate/category/{slug}` | `POST` | Bulk generate via Ollama |
| `/api/v1/generate/custom` | `POST` | Custom quote via OpenAI |
| `/api/v1/images/{slug}` | `POST` | Generate and persist themed artwork |

## Database Schema

- `categories`: canonical list of devotional/philosophical themes (`slug`, `name`, `theme`).
- `quotes`: AI-generated and user-contributed text (`text`, `language`, `tone`, `source`, FK `category_id`).
- `users`: optional author records (future use for leaderboards/auth).
- `images`: AI artwork metadata linked to categories/quotes.

Initial migration: `alembic/versions/0001_initial.py`.

## Deployment Considerations

- Separate deploy targets (`frontend` → Vercel, `backend` → Fly.io/Render) with shared `.env` secrets.
- Use Cloudflare R2 or S3 for storing generated images; stub client in `app/services/image_generator.py`.
- Replace scheduler with managed solutions (Temporal, Celery workers) when scaling beyond single instance.
- Add caching (Redis) for featured quote and category lists.

## Extension Hooks

- Multi-language storage (add `language` filters to DB queries; extend seeding script).
- Telegram bot or email digest using backend tasks.
- User leaderboards referencing `quotes.created_by_id` once auth provider is connected (Clerk/Supabase).

