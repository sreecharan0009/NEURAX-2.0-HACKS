from app.agents.account_intelligence_agent import AccountIntelligenceAgent
from app.agents.email_response_agent import EmailResponseAgent
from app.agents.next_best_action_agent import NextBestActionAgent
from app.agents.opportunity_analysis_agent import OpportunityAnalysisAgent
from app.agents.proposal_generation_agent import ProposalGenerationAgent
from app.services.llm_service import LLMService


class AgentOrchestrator:
    """OpenClaw-style coordinator that routes tasks to specialized agents."""

    def __init__(self) -> None:
        llm = LLMService()
        self.account_agent = AccountIntelligenceAgent(llm)
        self.opportunity_agent = OpportunityAnalysisAgent(llm)
        self.email_agent = EmailResponseAgent(llm)
        self.proposal_agent = ProposalGenerationAgent(llm)
        self.next_action_agent = NextBestActionAgent(llm)

    async def analyze_account(self, payload: dict) -> dict:
        return await self.account_agent.run(payload)

    async def analyze_opportunity(self, payload: dict) -> dict:
        return await self.opportunity_agent.run(payload)

    async def generate_email(self, payload: dict) -> dict:
        return await self.email_agent.run(payload)

    async def generate_proposal(self, payload: dict) -> dict:
        return await self.proposal_agent.run(payload)

    async def next_best_action(self, payload: dict) -> dict:
        return await self.next_action_agent.run(payload)
