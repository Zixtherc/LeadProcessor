# data, path
import json
import os

# for fasapi
from fastapi import FastAPI, Depends, HTTPException
from redis.asyncio import Redis

# security
from app.shared.schemas import LeadCreate
from app.shared.security import get_current_affiliate

app = FastAPI(title= 'Landing Service (Service 1)')

# setups
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
redis_client = Redis.from_url(REDIS_URL)

@app.post('/lead')
async def receive_lead(
    lead: LeadCreate, 
    current_aff_id: int = Depends(get_current_affiliate)
):
    
    if lead.affiliate_id != current_aff_id:
        raise HTTPException(
            status_code=400, 
            detail='Affiliate ID mismatch. You can only send leads for your own ID'
        )

    # serialize data
    lead_data = lead.model_dump()
    
    # put in redis queue
    await redis_client.rpush('leads_queue', json.dumps(lead_data))
    
    return {'status': 'accepted', 'message': 'Lead is being processed'}