# imports
from fastapi import FastAPI, Depends, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

# time
from datetime import datetime

# modules
from app.shared.database import get_db
from app.shared.models import Lead
from app.shared.schemas import AnalyticsResponse
from app.shared.security import get_current_affiliate

# setups
app = FastAPI(title='Core Service (Service 2)')

@app.get('/leads', response_model=AnalyticsResponse)
async def get_analytics(
    date_from: datetime,
    date_to: datetime,
    group = Query('date', regex='^(date|offer)$'),
    db = Depends(get_db),
    affiliate_id = Depends(get_current_affiliate)
):
    # base request
    stmt = select(Lead).where(
        Lead.affiliate_id == affiliate_id,
        Lead.created_at.between(date_from, date_to)
    )

    # request
    result = await db.execute(stmt)
    leads = result.scalars().all()
    
    return {
        'count': len(leads),
        'leads': leads
    }