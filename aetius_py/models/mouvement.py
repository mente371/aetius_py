"""
Mouvement model - Transaction/Movement records
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, Integer, Boolean
from .base import BaseModel


class Mouvement(BaseModel):
    """
    Financial transactions/movements in accounts.
    Records buys, sells, dividends, fees, and other account movements.
    """
    __tablename__ = 'mouvement'
    
    # Transaction Identification
    code = Column(String(20), default='NewCode', nullable=False)
    cle = Column(Integer, default=0, nullable=True, index=True)  # Key/reference number
    
    # Transaction Type & Status
    type_mv = Column(String(3), nullable=False)  # Movement type (ACH=buy, VEN=sell, etc.)
    etat = Column(String(1), default='E', nullable=False)  # Status (E=entered, L=lettered, etc.)
    
    # Transaction Date
    date = Column(Date, nullable=False, index=True)
    
    # Account & Classification
    compte = Column(String(3), nullable=False)  # Account code
    sscompte = Column(String(2), nullable=True)  # Sub-account
    ca = Column(String(50), nullable=True)  # Category/class
    
    # Securities Info
    libelle1 = Column(String(100), default='NewLibelle', nullable=False)  # Security description
    libelle2 = Column(String(100), default='NewLibelle', nullable=True)  # Secondary description
    
    # Pricing
    quantite = Column(Float, default=0, nullable=False)  # Quantity
    pubrut = Column(Float, default=0, nullable=False)  # Gross unit price
    punet = Column(Float, default=0, nullable=True)   # Net unit price
    
    # Amounts
    montantbrut = Column(Float, default=0, nullable=False)  # Gross amount
    montantnet = Column(Float, default=0, nullable=False)  # Net amount
    cout = Column(Float, default=0, nullable=True)  # Cost (transient in original)
    
    # Currency
    devise = Column(String(3), default='EUR', nullable=False)
    tx_devise = Column(Float, default=1, nullable=False)  # Exchange rate
    
    # Fees & Taxes
    frais_ht = Column(Float, default=0, nullable=True)  # Fees (excl. tax)
    taxe = Column(Float, default=0, nullable=True)  # Tax amount
    
    # Lettering (accounting)
    lettre = Column(String(20), nullable=True)  # Letter code
    b_lettre = Column(Boolean, default=False, nullable=True)  # Is lettered flag
    
    def __repr__(self):
        return f"<Mouvement(code='{self.code}', type='{self.type_mv}', date='{self.date}')>"
