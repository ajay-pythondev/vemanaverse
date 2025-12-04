from __future__ import annotations

import logging
from typing import Any

import httpx

from app.core.config import settings


logger = logging.getLogger(__name__)


class OllamaClient:
  def __init__(self, base_url: str | None = None, model: str = "gemma3:latest"):
    self._base_url = base_url or (settings.ollama_base_url if settings.ollama_base_url else "http://localhost:11434")
    self._model = model

  async def generate_quotes(self, category: str, language: str = "en", count: int = 10) -> list[str]:
    payload = {
      "model": self._model,
      "prompt": self._build_prompt(category=category, language=language, count=count)
    }

    logger.debug("Requesting Ollama generation", extra={"category": category, "count": count})

    async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
      response = await client.post(f"{self._base_url}/api/generate", json=payload)
      response.raise_for_status()
      data = response.json()

    return self._parse_response(data)

  @staticmethod
  def _build_prompt(*, category: str, language: str, count: int) -> str:
    return (
      "You are a master poet of Indian wisdom traditions. "
      "Generate concise, original quotes or slokas that fit the category provided. "
      "Each quote must be <= 2 sentences. Return them as a JSON array of strings.\n"
      f"Category: {category}\nLanguage: {language}\nCount: {count}"
    )

  @staticmethod
  def _parse_response(data: Any) -> list[str]:
    if isinstance(data, dict) and "quotes" in data:
      return list(map(str, data["quotes"]))
    if isinstance(data, list):
      return list(map(str, data))
    if isinstance(data, dict) and "response" in data:
      return [str(data["response"])]
    return []


ollama_client = OllamaClient()

