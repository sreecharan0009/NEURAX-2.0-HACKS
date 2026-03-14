import asyncio
import smtplib
from email.message import EmailMessage
from typing import Any

from app.core.config import settings


class EmailService:
    """Email integration layer using SMTP transport."""

    async def parse_incoming_email(self, payload: dict[str, Any]) -> dict[str, str]:
        body = payload.get("body") or payload.get("text") or payload.get("raw") or ""
        return {
            "subject": payload.get("subject") or "Customer Request",
            "body": body,
            "from": payload.get("from") or payload.get("from_email") or "customer@example.com",
            "to": payload.get("to") or payload.get("to_email") or settings.smtp_user,
        }

    async def send_email(self, to_email: str, subject: str, body: str) -> None:
        if not settings.smtp_host or not settings.smtp_user:
            return

        sender = settings.email_from_address or settings.smtp_user
        from_display = f"{settings.email_from_name} <{sender}>"

        message = EmailMessage()
        message["From"] = from_display
        message["To"] = to_email
        message["Subject"] = subject
        message.set_content(body)

        await asyncio.to_thread(self._send_smtp_blocking, message)

    def _send_smtp_blocking(self, message: EmailMessage) -> None:
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=30) as server:
            server.starttls()
            server.login(settings.smtp_user, settings.smtp_password)
            server.send_message(message)
