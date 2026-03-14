from app.agents.base import BaseAgent
from app.prompts.templates import ACCOUNT_INTELLIGENCE_SYSTEM


class AccountIntelligenceAgent(BaseAgent):
    async def run(self, payload: dict) -> dict:
        user_prompt = (
            "Summarize this account context with revenue, deal history, engagement trends, and action items:\n"
            f"{payload}"
        )
        insight = await self.llm_service.generate(ACCOUNT_INTELLIGENCE_SYSTEM, user_prompt)
        return {"insight": insight}
