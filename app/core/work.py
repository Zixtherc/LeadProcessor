# async, data, path, hash
import asyncio
import json
import os
import hashlib

# main imports
from redis.asyncio import Redis
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

# modules
from app.shared.database import AsyncSessionLocal
from app.shared.models import Lead

async def process_leads():
    # Connecting
    redis_client = Redis.from_url(os.getenv('REDIS_URL', 'redis://localhost:6379/0'))
    print('Worker started. Waiting for leads...')

    while True:
        # waiting for data
        raw_data = await redis_client.blpop('leads_queue')
        if not raw_data:
            continue

        # serialize
        lead_dict = json.loads(raw_data[1])
        
        # Uniqe key (name + phone + offer + aff)
        unique_str = f'{lead_dict['name']}:{lead_dict['phone']}:{lead_dict['offer_id']}:{lead_dict['affiliate_id']}'
        lead_hash = hashlib.md5(unique_str.encode()).hexdigest()
        lock_key = f'lock:lead:{lead_hash}'

        # cheking deduplication 
        is_new = await redis_client.set(lock_key, '1', ex=600, nx=True)
        
        
        if not is_new:
            print(f'Duplicate lead detected for {lead_dict['name']}. Skipping.')
            continue

        # writing in db
        async with AsyncSessionLocal() as session:
            new_lead = Lead(**lead_dict)
            session.add(new_lead)
            await session.commit()
            print(f'Lead for {lead_dict['name']} successfully saved to DB.')

# start
if __name__ == '__main__':
    asyncio.run(process_leads())