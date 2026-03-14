from pydantic import BaseModel


class AnalyzeAccountRequest(BaseModel):
    account_id: str


class AnalyzeAccountResponse(BaseModel):
    account_id: str
    insight: str


class GenerateEmailRequest(BaseModel):
    account_id: str
    customer_email: str
    tone: str = "professional"


class GenerateEmailResponse(BaseModel):
    subject: str
    body: str


class GenerateProposalRequest(BaseModel):
    account_id: str
    opportunity_id: str
    client_overview: str
    problem_statement: str
    proposed_solution: str
    pricing: str
    timeline: str


class GenerateProposalResponse(BaseModel):
    proposal_markdown: str


class NextBestActionRequest(BaseModel):
    account_id: str
    opportunity_id: str


class NextBestActionResponse(BaseModel):
    recommendation: str


class WebhookEmailRequest(BaseModel):
    account_id: str
    from_email: str
    to_email: str
    subject: str
    body: str
    tone: str = "professional"


class WebhookEmailResponse(BaseModel):
    status: str
    generated_subject: str
    generated_body: str
