from __future__ import annotations

import logging
from typing import Any

import httpx

from app.core.config import settings


logger = logging.getLogger(__name__)


class OpenAIClient:
  def __init__(self, api_key: str | None = "ollama", base_url: str = "http://localhost:11434/v1"):
    self._api_key = api_key or settings.openai_api_key
    self._base_url = base_url

  async def create_quote(self, *, prompt: str, deity: str | None, tone: str | None, language: str) -> str:
    if not self._api_key:
      raise RuntimeError("OpenAI API key is not configured")

    system_prompt = (
      "You are Vemana, a poet-sage channelling devotional and philosophical wisdom."  # noqa: E501
    )
    user_prompt = self._build_prompt(prompt=prompt, deity=deity, tone=tone, language=language)

    print(user_prompt, "user prompt")

    headers = {
      "Authorization": f"Bearer {self._api_key}",
      "Content-Type": "application/json"
    }

    payload: dict[str, Any] = {
      "model": "gemma3:latest",
      "messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
      ],
      "temperature": 0.9,
      "max_tokens": 180
    }

    logger.debug("Requesting OpenAI quote", extra={"tone": tone, "language": language})

    async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
      response = await client.post(f"{self._base_url}/chat/completions", json=payload, headers=headers)
      response.raise_for_status()
      data = response.json()

    return data["choices"][0]["message"]["content"].strip()

  @staticmethod
  def _build_prompt(*, prompt: str, deity: str | None, tone: str | None, language: str) -> str:
    details = []
    if deity:
      details.append(f"Deity focus: {deity}")
    if tone:
      details.append(f"Tone: {tone}")

    detail_str = " | ".join(details)
    return (
      f"Compose a single original quote in {language}."
      f" Theme: {prompt}. {detail_str}. Keep it under 40 words."
    )


openai_client = OpenAIClient()

