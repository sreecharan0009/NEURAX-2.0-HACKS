from datetime import datetime, timezone
from typing import Any

import httpx
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.db.models.account import Account
from app.db.models.activity import Activity
from app.db.models.contact import Contact
from app.db.models.opportunity import Opportunity


class SalesforceService:
    """Salesforce integration service with OAuth, SOQL access, and DB caching."""

    def __init__(self) -> None:
        self.api_version = settings.salesforce_api_version

    async def _authenticate(self) -> tuple[str, str]:
        payload = {
            "grant_type": "password",
            "client_id": settings.salesforce_client_id,
            "client_secret": settings.salesforce_client_secret,
            "username": settings.salesforce_username,
            "password": f"{settings.salesforce_password}{settings.salesforce_security_token}",
        }
        auth_url = f"https://{settings.salesforce_domain}.salesforce.com/services/oauth2/token"

        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(auth_url, data=payload)
            response.raise_for_status()
            data = response.json()

        return data["access_token"], data["instance_url"]

    async def _query(self, soql: str) -> list[dict[str, Any]]:
        if not settings.salesforce_client_id:
            return []

        access_token, instance_url = await self._authenticate()
        query_url = f"{instance_url}/services/data/{self.api_version}/query"
        headers = {"Authorization": f"Bearer {access_token}"}

        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.get(query_url, params={"q": soql}, headers=headers)
            response.raise_for_status()
            data = response.json()

        return data.get("records", [])

    async def _upsert_account_cache(self, db: AsyncSession, record: dict[str, Any]) -> None:
        salesforce_id = record.get("Id")
        if not salesforce_id:
            return

        result = await db.execute(select(Account).where(Account.salesforce_id == salesforce_id))
        account = result.scalar_one_or_none()
        if account is None:
            account = Account(salesforce_id=salesforce_id, name=record.get("Name") or "Unknown")
            db.add(account)

        account.name = record.get("Name") or account.name
        account.industry = record.get("Industry") or ""
        account.annual_revenue = float(record.get("AnnualRevenue") or 0.0)
        account.engagement_summary = record.get("Description") or ""

    async def _upsert_contact_cache(self, db: AsyncSession, record: dict[str, Any], account_id: str) -> None:
        salesforce_id = record.get("Id")
        if not salesforce_id:
            return

        result = await db.execute(select(Contact).where(Contact.salesforce_id == salesforce_id))
        contact = result.scalar_one_or_none()
        if contact is None:
            contact = Contact(salesforce_id=salesforce_id, account_salesforce_id=account_id, full_name="")
            db.add(contact)

        contact.account_salesforce_id = account_id
        contact.full_name = (record.get("Name") or "").strip()
        contact.email = record.get("Email") or ""
        contact.title = record.get("Title") or ""

    async def _upsert_opportunity_cache(self, db: AsyncSession, record: dict[str, Any]) -> None:
        salesforce_id = record.get("Id")
        if not salesforce_id:
            return

        result = await db.execute(select(Opportunity).where(Opportunity.salesforce_id == salesforce_id))
        opportunity = result.scalar_one_or_none()
        if opportunity is None:
            opportunity = Opportunity(
                salesforce_id=salesforce_id,
                account_salesforce_id=record.get("AccountId") or "",
                name=record.get("Name") or "Unnamed Opportunity",
            )
            db.add(opportunity)

        close_date = None
        if record.get("CloseDate"):
            close_date = datetime.fromisoformat(f"{record['CloseDate']}T00:00:00+00:00")

        opportunity.account_salesforce_id = record.get("AccountId") or ""
        opportunity.name = record.get("Name") or opportunity.name
        opportunity.stage = record.get("StageName") or "Prospecting"
        opportunity.amount = float(record.get("Amount") or 0.0)
        opportunity.close_date = close_date

    async def _upsert_activity_cache(self, db: AsyncSession, record: dict[str, Any], account_id: str) -> None:
        salesforce_id = record.get("Id")
        if not salesforce_id:
            return

        result = await db.execute(select(Activity).where(Activity.salesforce_id == salesforce_id))
        activity = result.scalar_one_or_none()
        if activity is None:
            activity = Activity(salesforce_id=salesforce_id, account_salesforce_id=account_id)
            db.add(activity)

        activity.account_salesforce_id = account_id
        activity.activity_type = record.get("TaskSubtype") or "task"
        activity.subject = record.get("Subject") or ""
        activity.notes = record.get("Description") or ""

    async def sync_accounts(self, db: AsyncSession) -> list[dict[str, Any]]:
        soql = (
            "SELECT Id, Name, Industry, AnnualRevenue, Description "
            "FROM Account ORDER BY LastModifiedDate DESC LIMIT 50"
        )

        records: list[dict[str, Any]] = []
        try:
            records = await self._query(soql)
            for record in records:
                await self._upsert_account_cache(db, record)
            await db.commit()
        except Exception:
            await db.rollback()

        cache_result = await db.execute(select(Account).order_by(Account.updated_at.desc()).limit(50))
        accounts = cache_result.scalars().all()
        return [
            {
                "salesforce_id": account.salesforce_id,
                "name": account.name,
                "industry": account.industry,
                "annual_revenue": account.annual_revenue,
                "engagement_summary": account.engagement_summary,
            }
            for account in accounts
        ]

    async def get_account_history(self, db: AsyncSession, account_id: str) -> dict[str, Any]:
        opportunities_soql = (
            "SELECT Id, Name, StageName, Amount, AccountId, CloseDate "
            f"FROM Opportunity WHERE AccountId = '{account_id}' "
            "ORDER BY LastModifiedDate DESC LIMIT 20"
        )
        contacts_soql = (
            "SELECT Id, Name, Email, Title, AccountId "
            f"FROM Contact WHERE AccountId = '{account_id}' LIMIT 20"
        )
        activities_soql = (
            "SELECT Id, Subject, Description, TaskSubtype, CreatedDate "
            f"FROM Task WHERE WhatId = '{account_id}' ORDER BY CreatedDate DESC LIMIT 20"
        )

        opportunities: list[dict[str, Any]] = []
        contacts: list[dict[str, Any]] = []
        activities: list[dict[str, Any]] = []
        try:
            opportunities = await self._query(opportunities_soql)
            contacts = await self._query(contacts_soql)
            activities = await self._query(activities_soql)

            for opp in opportunities:
                await self._upsert_opportunity_cache(db, opp)
            for contact in contacts:
                await self._upsert_contact_cache(db, contact, account_id)
            for activity in activities:
                await self._upsert_activity_cache(db, activity, account_id)
            await db.commit()
        except Exception:
            await db.rollback()

        cached_account_result = await db.execute(select(Account).where(Account.salesforce_id == account_id))
        cached_account = cached_account_result.scalar_one_or_none()
        cached_opp_result = await db.execute(
            select(Opportunity).where(Opportunity.account_salesforce_id == account_id).limit(20)
        )
        cached_activity_result = await db.execute(
            select(Activity).where(Activity.account_salesforce_id == account_id).limit(20)
        )

        past_deals = [opp.name for opp in cached_opp_result.scalars().all()]
        engagement = (
            f"{len(cached_activity_result.scalars().all())} recent tasks and activities recorded"
        )
        risk_flags: list[str] = []
        if len(past_deals) == 0:
            risk_flags.append("No recent opportunities")

        return {
            "account_id": account_id,
            "account_name": cached_account.name if cached_account else "Unknown",
            "past_deals": past_deals,
            "engagement": engagement,
            "risk_flags": risk_flags,
            "snapshot_time": datetime.now(timezone.utc).isoformat(),
        }

    async def get_opportunity_context(self, db: AsyncSession, opportunity_id: str) -> dict[str, Any]:
        soql = (
            "SELECT Id, Name, StageName, Amount, AccountId, CloseDate, LastActivityDate "
            f"FROM Opportunity WHERE Id = '{opportunity_id}' LIMIT 1"
        )

        stage = "Prospecting"
        amount = 0.0
        days_since_last_activity = 30
        try:
            records = await self._query(soql)
            if records:
                record = records[0]
                await self._upsert_opportunity_cache(db, record)
                await db.commit()
                stage = record.get("StageName") or stage
                amount = float(record.get("Amount") or 0.0)
                last_activity = record.get("LastActivityDate")
                if last_activity:
                    dt = datetime.fromisoformat(f"{last_activity}T00:00:00+00:00")
                    days_since_last_activity = max(0, (datetime.now(timezone.utc) - dt).days)
        except Exception:
            await db.rollback()

        cached_result = await db.execute(
            select(Opportunity).where(Opportunity.salesforce_id == opportunity_id)
        )
        cached = cached_result.scalar_one_or_none()
        if cached is not None:
            stage = cached.stage
            amount = cached.amount

        return {
            "opportunity_id": opportunity_id,
            "stage": stage,
            "amount": amount,
            "last_interaction_days": days_since_last_activity,
            "customer_engagement_score": 70.0,
            "competitor_present": False,
        }
