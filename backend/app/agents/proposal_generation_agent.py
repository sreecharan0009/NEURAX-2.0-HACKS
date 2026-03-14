from app.agents.base import BaseAgent
from app.prompts.templates import PROPOSAL_GENERATION_SYSTEM


class ProposalGenerationAgent(BaseAgent):
    async def run(self, payload: dict) -> dict:
        user_prompt = (
            "Generate a structured proposal in markdown with sections: "
            "Client Overview, Problem Statement, Proposed Solution, Pricing, Timeline.\n"
            f"Input:\n{payload}"
        )
        proposal = await self.llm_service.generate(PROPOSAL_GENERATION_SYSTEM, user_prompt)
        return {"proposal_markdown": proposal}
