"""
Devise model - Currency exchange rates
"""
from sqlalchemy import Column, String, Float
from .base import BaseModel


class Devise(BaseModel):
    """
    Currency exchange rates.
    Stores conversion rates for different currencies.
    """
    __tablename__ = 'devise'
    
    # Currency Code (1-4 characters)
    code = Column(String(4), nullable=False, unique=True, index=True)
    
    # Exchange Rate
    taux = Column(Float, default=0, nullable=False)  # Exchange rate
    
    def __repr__(self):
        return f"<Devise(code='{self.code}', taux={self.taux})>"
