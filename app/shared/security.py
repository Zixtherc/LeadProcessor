# .env file
import os
from pathlib import Path
from dotenv import load_dotenv
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(os.path.join(BASE_DIR, '.env'))

# imports
from fastapi import HTTPException, Security, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import jwt, JWTError
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

# modules
from app.shared.database import get_db
from app.shared.models import Affiliate

# setups
SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = os.getenv('ALGORITHM')
security = HTTPBearer()

if not SECRET_KEY or not ALGORITHM:
    raise ValueError(f'SECRET_KEY or ALGORITHM not found. Check path: {BASE_DIR / ".env"}')

async def get_current_affiliate(
        auth: HTTPAuthorizationCredentials = Security(security),
        db: AsyncSession = Depends(get_db)
        ):
    
    try:
        payload = jwt.decode(auth.credentials, SECRET_KEY, algorithms=[ALGORITHM])
        affiliate_id = payload.get("id")

        if affiliate_id is None:
            raise HTTPException(
                status_code=403, 
                detail='Token must contain an affiliate identifier'
            )
        
        query = select(Affiliate).where(Affiliate.id == affiliate_id)
        result = await db.execute(query)
        affiliate = result.scalar_one_or_none()

        if not affiliate:
            raise HTTPException(
                status_code=403, 
                detail='Affiliate not found in the system'
            )
        return affiliate_id
    
    except JWTError:
        raise HTTPException(
            status_code=403, 
            detail='Invalid or expired token'
        )