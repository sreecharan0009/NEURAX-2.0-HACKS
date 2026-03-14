from datetime import datetime

from sqlalchemy import DateTime, Float, String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.models.base import Base, TimestampMixin


class Opportunity(Base, TimestampMixin):
    __tablename__ = "opportunities"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    salesforce_id: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    account_salesforce_id: Mapped[str] = mapped_column(String(64), index=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    stage: Mapped[str] = mapped_column(String(120), default="Prospecting")
    amount: Mapped[float] = mapped_column(Float, default=0.0)
    close_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)
