from datetime import datetime

from pydantic import BaseModel


class AccountResponse(BaseModel):
    salesforce_id: str
    name: str
    industry: str
    annual_revenue: float
    engagement_summary: str


class OpportunityInput(BaseModel):
    opportunity_id: str
    stage: str
    amount: float
    last_interaction_days: int
    customer_engagement_score: float
    competitor_present: bool


class OpportunityAnalysisResponse(BaseModel):
    win_probability: float
    risk_factors: list[str]
    deal_health_score: float
    summary: str


class ActivitySummary(BaseModel):
    activity_type: str
    subject: str
    notes: str
    created_at: datetime | None = None
