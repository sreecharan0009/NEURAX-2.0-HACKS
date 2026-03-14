from app.agents.base import BaseAgent
from app.prompts.templates import NEXT_BEST_ACTION_SYSTEM


class NextBestActionAgent(BaseAgent):
    async def run(self, payload: dict) -> dict:
        user_prompt = f"Recommend the next best sales action for this context:\n{payload}"
        recommendation = await self.llm_service.generate(NEXT_BEST_ACTION_SYSTEM, user_prompt)
        return {"recommendation": recommendation}
