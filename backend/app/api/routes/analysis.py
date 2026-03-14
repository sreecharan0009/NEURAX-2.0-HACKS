from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.agents.orchestrator import AgentOrchestrator
from app.api.deps import get_current_user, get_db
from app.db.models.user import User
from app.schemas.ai import (
    AnalyzeAccountRequest,
    AnalyzeAccountResponse,
    GenerateEmailRequest,
    GenerateEmailResponse,
    GenerateProposalRequest,
    GenerateProposalResponse,
    NextBestActionRequest,
    NextBestActionResponse,
)
from app.schemas.crm import OpportunityAnalysisResponse, OpportunityInput
from app.services.deal_intelligence import DealHealthInput, DealIntelligenceService
from app.services.salesforce_service import SalesforceService

router = APIRouter(tags=["ai"])
orchestrator = AgentOrchestrator()
crm_service = SalesforceService()
deal_service = DealIntelligenceService()


@router.post("/analyze-account", response_model=AnalyzeAccountResponse)
async def analyze_account(
    payload: AnalyzeAccountRequest,
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> AnalyzeAccountResponse:
    account_history = await crm_service.get_account_history(db, payload.account_id)
    agent_result = await orchestrator.analyze_account(account_history)
    return AnalyzeAccountResponse(account_id=payload.account_id, insight=agent_result["insight"])


@router.post("/analyze-opportunity", response_model=OpportunityAnalysisResponse)
async def analyze_opportunity(
    payload: OpportunityInput,
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> OpportunityAnalysisResponse:
    crm_context = await crm_service.get_opportunity_context(db, payload.opportunity_id)
    merged = {
        **crm_context,
        **payload.model_dump(),
    }
    deal_input = DealHealthInput(
        stage=merged["stage"],
        last_interaction_days=merged["last_interaction_days"],
        customer_engagement_score=merged["customer_engagement_score"],
        competitor_present=merged["competitor_present"],
    )
    health_score = deal_service.calculate_deal_health_score(deal_input)
    risk_factors: list[str] = []
    if merged["last_interaction_days"] > 10:
        risk_factors.append("Stale activity")
    if merged["competitor_present"]:
        risk_factors.append("Competitive pressure")
    if merged["customer_engagement_score"] < 50:
        risk_factors.append("Low customer engagement")

    agent_result = await orchestrator.analyze_opportunity(merged)

    return OpportunityAnalysisResponse(
        win_probability=min(0.99, max(0.05, health_score / 100)),
        risk_factors=risk_factors,
        deal_health_score=health_score,
        summary=agent_result["analysis"],
    )


@router.post("/generate-email", response_model=GenerateEmailResponse)
async def generate_email(
    payload: GenerateEmailRequest,
    _: User = Depends(get_current_user),
) -> GenerateEmailResponse:
    result = await orchestrator.generate_email(payload.model_dump())
    content = result["email"]

    subject = "Follow-up from your sales representative"
    body = content
    if "Subject:" in content and "Body:" in content:
        lines = content.splitlines()
        for line in lines:
            if line.lower().startswith("subject:"):
                subject = line.split(":", 1)[1].strip()
        body = "\n".join(lines)

    return GenerateEmailResponse(subject=subject, body=body)


@router.post("/generate-proposal", response_model=GenerateProposalResponse)
async def generate_proposal(
    payload: GenerateProposalRequest,
    _: User = Depends(get_current_user),
) -> GenerateProposalResponse:
    result = await orchestrator.generate_proposal(payload.model_dump())
    return GenerateProposalResponse(proposal_markdown=result["proposal_markdown"])


@router.post("/next-best-action", response_model=NextBestActionResponse)
async def next_best_action(
    payload: NextBestActionRequest,
    _: User = Depends(get_current_user),
) -> NextBestActionResponse:
    result = await orchestrator.next_best_action(payload.model_dump())
    return NextBestActionResponse(recommendation=result["recommendation"])
