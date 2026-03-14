from abc import ABC, abstractmethod
from typing import Any

from app.services.llm_service import LLMService


class BaseAgent(ABC):
    def __init__(self, llm_service: LLMService) -> None:
        self.llm_service = llm_service

    @abstractmethod
    async def run(self, payload: dict[str, Any]) -> dict[str, Any]:
        pass
