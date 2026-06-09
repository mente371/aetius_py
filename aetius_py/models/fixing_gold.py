"""
FixingGold model - Gold pricing data
"""
from datetime import datetime
from sqlalchemy import Column, Float, Date
from .base import BaseModel


class FixingGold(BaseModel):
    """
    Gold daily fixing prices in multiple currencies.
    Stores daily gold market data for valuation and analysis.
    """
    __tablename__ = 'fixing_gold'
    
    # Date
    date = Column(Date, nullable=False, unique=True, index=True)
    
    # Gold Prices in Different Currencies
    cours_eur = Column(Float, default=0, nullable=False)  # Gold price in EUR
    cours_usd = Column(Float, default=0, nullable=False)  # Gold price in USD
    cours_gbp = Column(Float, default=0, nullable=True)   # Gold price in GBP
    
    def __repr__(self):
        return f"<FixingGold(date='{self.date}', eur={self.cours_eur}, usd={self.cours_usd})>"
