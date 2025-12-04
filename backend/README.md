# VemanaVerse Backend

FastAPI service orchestrating quote generation, storage, and scheduling for VemanaVerse.io.

## Quickstart

1. Create a virtual environment and install dependencies:

   ```bash
   cd backend
   python -m venv .venv
   source .venv/bin/activate
   pip install -e .
   ```

2. Configure environment variables (copy `.env.example` to `.env`). Key values:

   - `DATABASE_URL` (defaults to `sqlite+aiosqlite:///./vemanaverse.db` for local dev)
   - `OPENAI_API_KEY` for custom quote generation
   - `OLLAMA_BASE_URL` for local bulk quote generation (e.g. `http://localhost:11434`)
   - `DALLE_API_KEY` for image synthesis
   - `CORS_ORIGINS` array of frontend URLs

3. Run database migrations:

   ```bash
   alembic upgrade head
   ```

4. Seed base categories:

   ```bash
   python -m app.scripts.seed_categories
   ```

5. Start the API:

   ```bash
   uvicorn app.main:app --reload
   ```

## API Overview

| Endpoint | Method | Description |
| --- | --- | --- |
| `/api/v1/quotes` | `GET` | List quotes with optional filters |
| `/api/v1/quotes/featured` | `GET` | Latest featured quote |
| `/api/v1/generate/category/{slug}` | `POST` | Generate quotes for a category via Ollama |
| `/api/v1/generate/custom` | `POST` | Create custom quote via OpenAI |
| `/api/v1/images/{slug}` | `POST` | Generate themed image |

Scheduler runs daily (`05:30 Asia/Kolkata`) to refresh categories using Ollama. Configure via `settings.scheduler_timezone`.

