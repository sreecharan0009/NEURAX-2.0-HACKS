from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user, get_db
from app.db.models.user import User
from app.schemas.crm import AccountResponse
from app.services.salesforce_service import SalesforceService

router = APIRouter(tags=["crm"])
service = SalesforceService()


@router.get("/accounts", response_model=list[AccountResponse])
async def get_accounts(
    _: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> list[AccountResponse]:
    records = await service.sync_accounts(db)
    return [AccountResponse(**record) for record in records]
