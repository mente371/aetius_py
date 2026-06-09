"""
Quote model - Historical price quotes
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, Integer, ForeignKey
from sqlalchemy.orm import relationship
from .base import BaseModel


class Quote(BaseModel):
    """
    Historical price quotes for securities.
    Stores OHLCV (Open, High, Low, Close, Volume) data.
    """
    __tablename__ = 'quote'
    
    # Reference to Value (security)
    value_id = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)
    
    # Quote Data
    code = Column(String(20), nullable=True)  # Security code
    date = Column(Date, nullable=False, index=True)
    
    # OHLCV Data
    ouverture = Column(Float, default=0, nullable=True)  # Opening price
    plushaut = Column(Float, default=0, nullable=False)  # High price
    plusbas = Column(Float, default=0, nullable=False)   # Low price
    cours = Column(Float, default=0, nullable=False)  # Closing price
    volume = Column(Integer, default=0, nullable=True)  # Trading volume
    
    # Change
    varj = Column(Float, default=0, nullable=False)  # Daily change %
    
    # Relationships - use back_populates to link with Value.quotes
    value = relationship('Value', foreign_keys=[value_id], back_populates='quotes')
    
    def __repr__(self):
        return f"<Quote(code='{self.code}', date='{self.date}', cours={self.cours})>"
