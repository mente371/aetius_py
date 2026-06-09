"""
Compte model - Account/Portfolio entity
"""
from sqlalchemy import Column, String, Numeric, Boolean
from .base import BaseModel


class Compte(BaseModel):
    """
    Bank/Investment account or portfolio.
    Tracks individual accounts with their configuration and fees.
    """
    __tablename__ = 'compte'
    
    # Account Identification
    code = Column(String(20), default='newCode', nullable=False, unique=True, index=True)
    nom = Column(String(100), default='newNom', nullable=False)
    
    # Account Classification
    sscompte = Column(String(50), nullable=True)  # Sub-account code
    
    # Currency
    devise = Column(String(3), nullable=False, index=True)
    
    # Financial Terms
    seuil = Column(Numeric(10, 2), default=7.95, nullable=True)  # Minimum threshold
    frais_ht = Column(Numeric(10, 5), default=0.0025, nullable=True)  # Fees (excl. tax)
    taxe = Column(Numeric(10, 2), default=0, nullable=True)  # Tax on fees
    
    # Status
    inclus = Column(Boolean, default=True, nullable=True)  # Included in calculations
    
    def __repr__(self):
        return f"<Compte(code='{self.code}', nom='{self.nom}', devise='{self.devise}')>"
