# time
from datetime import datetime
# db
from sqlalchemy import ForeignKey, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# parent
class Base(DeclarativeBase):
    pass

# Affiliate db
class Affiliate(Base):
    __tablename__ = "affiliates"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

# Offer db
class Offer(Base):
    __tablename__ = "offers"
    
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


# Lead db
class Lead(Base):
    __tablename__ = "leads"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]
    phone: Mapped[str]
    country: Mapped[str]
    
    offer_id: Mapped[int] = mapped_column(ForeignKey("offers.id"))
    affiliate_id: Mapped[int] = mapped_column(ForeignKey("affiliates.id"))
    
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())