from typing import Any

import httpx

from app.core.config import settings


class LLMService:
    """Thin GPT-style API client used by all agents."""

    async def generate(self, system_prompt: str, user_prompt: str) -> str:
        if not settings.llm_api_key:
            return (
                "LLM API key is not configured. "
                "Set LLM_API_KEY in your environment to enable real generation."
            )

        payload: dict[str, Any] = {
            "model": settings.llm_model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "temperature": 0.2,
        }

        headers = {
            "Authorization": f"Bearer {settings.llm_api_key}",
            "Content-Type": "application/json",
        }

        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                f"{settings.llm_base_url}/chat/completions", json=payload, headers=headers
            )
            response.raise_for_status()
            data = response.json()

        return data["choices"][0]["message"]["content"]
