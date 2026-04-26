# valid
from pydantic import BaseModel, Field
# time
from datetime import datetime
# types
from typing import List

# DTA
class LeadCreate(BaseModel):
    name: str
    phone: str
    country: str = Field(..., min_length=2, max_length=2, description="ISO 3166-1 alpha-2")
    offer_id: int
    affiliate_id: int

# input shem
class LeadOut(LeadCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Analytics shem (output)
class AnalyticsResponse(BaseModel):
    count: int
    leads: List[LeadOut]