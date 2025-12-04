from __future__ import annotations

import logging
from typing import Any

import httpx

from app.core.config import settings


logger = logging.getLogger(__name__)


class ImageGenerator:
  def __init__(self, api_key: str | None = None):
    self._api_key = api_key or settings.dalle_api_key

  async def generate_image(self, *, prompt: str, category: str) -> str:
    if not self._api_key:
      raise RuntimeError("DALL·E API key is not configured")

    headers = {
      "Authorization": f"Bearer {self._api_key}",
      "Content-Type": "application/json"
    }
    payload: dict[str, Any] = {
      "model": "gpt-image-1",
      "prompt": self._build_prompt(prompt=prompt, category=category),
      "size": "1024x1024"
    }

    async with httpx.AsyncClient(timeout=httpx.Timeout(60.0)) as client:
      response = await client.post("https://api.openai.com/v1/images/generations", headers=headers, json=payload)
      response.raise_for_status()
      data = response.json()

    return data["data"][0]["url"]

  @staticmethod
  def _build_prompt(*, prompt: str, category: str) -> str:
    return (
      "Divine Indian spiritual art, ethereal lighting, sacred geometry, pastel gradients, {category}. "
      "Overlay quote background minimalistic, high resolution."
    ).format(category=category) + f" Additional theme: {prompt}"


image_generator = ImageGenerator()

