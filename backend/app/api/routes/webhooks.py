from fastapi import APIRouter, Header, HTTPException, status

from app.agents.orchestrator import AgentOrchestrator
from app.core.config import settings
from app.schemas.ai import (
    GenerateEmailRequest,
    WebhookEmailRequest,
    WebhookEmailResponse,
)
from app.services.email_service import EmailService

router = APIRouter(prefix="/webhooks", tags=["webhooks"])
orchestrator = AgentOrchestrator()
email_service = EmailService()


def _parse_generated_email(content: str) -> tuple[str, str]:
    subject = "Re: Your request"
    body = content
    if "Subject:" not in content:
        return subject, body

    lines = content.splitlines()
    body_lines: list[str] = []
    in_body = False
    for line in lines:
        lower = line.lower().strip()
        if lower.startswith("subject:"):
            subject = line.split(":", 1)[1].strip() or subject
            continue
        if lower.startswith("body:"):
            in_body = True
            continue
        if in_body:
            body_lines.append(line)

    if body_lines:
        body = "\n".join(body_lines).strip() or content
    return subject, body


@router.post("/n8n/customer-email", response_model=WebhookEmailResponse)
async def n8n_customer_email_webhook(
    payload: WebhookEmailRequest,
    x_n8n_secret: str | None = Header(default=None),
) -> WebhookEmailResponse:
    if settings.n8n_webhook_secret and x_n8n_secret != settings.n8n_webhook_secret:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid webhook secret")

    incoming = await email_service.parse_incoming_email(
        {
            "subject": payload.subject,
            "body": payload.body,
            "from": payload.from_email,
            "to": payload.to_email,
        }
    )

    generated = await orchestrator.generate_email(
        GenerateEmailRequest(
            account_id=payload.account_id,
            customer_email=(
                f"From: {incoming['from']}\n"
                f"Subject: {incoming['subject']}\n\n"
                f"{incoming['body']}"
            ),
            tone=payload.tone,
        ).model_dump()
    )
    generated_subject, generated_body = _parse_generated_email(generated["email"])

    await email_service.send_email(payload.from_email, generated_subject, generated_body)
    return WebhookEmailResponse(
        status="sent",
        generated_subject=generated_subject,
        generated_body=generated_body,
    )
