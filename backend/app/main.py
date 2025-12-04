from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import generation, health, images, quotes
from app.core.config import settings
from app.tasks.scheduler import scheduler


def create_app() -> FastAPI:
  app = FastAPI(title=settings.app_name)

  if settings.cors_origins:
    app.add_middleware(
      CORSMiddleware,
      allow_origins=[str(origin) for origin in settings.cors_origins],
      allow_credentials=True,
      allow_methods=["*"],
      allow_headers=["*"],
    )

  app.include_router(health.router)
  app.include_router(quotes.router, prefix=settings.api_v1_prefix)
  app.include_router(generation.router, prefix=settings.api_v1_prefix)
  app.include_router(images.router, prefix=settings.api_v1_prefix)

  @app.on_event("startup")
  async def startup() -> None:  # pragma: no cover - event loop bootstrap
    scheduler.start()

  return app


app = create_app()

