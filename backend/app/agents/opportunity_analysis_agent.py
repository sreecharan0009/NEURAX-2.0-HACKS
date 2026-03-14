from app.agents.base import BaseAgent
from app.prompts.templates import OPPORTUNITY_ANALYSIS_SYSTEM


class OpportunityAnalysisAgent(BaseAgent):
    async def run(self, payload: dict) -> dict:
        user_prompt = (
            "Analyze this opportunity for win probability, risk factors, and recommendations:\n"
            f"{payload}"
        )
        insight = await self.llm_service.generate(OPPORTUNITY_ANALYSIS_SYSTEM, user_prompt)
        return {"analysis": insight}
