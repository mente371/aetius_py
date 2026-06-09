"""
Pays model - Country data
"""
from sqlalchemy import Column, String, Float, Integer
from .base import BaseModel


class Pays(BaseModel):
    """
    Country information including risk metrics and tax rates.
    """
    __tablename__ = 'pays'
    
    # Country Identification
    code = Column(String(3), nullable=True, unique=True, index=True)  # ISO country code
    nom = Column(String(50), nullable=True)
    
    # Classification
    groupe = Column(String(50), nullable=True)  # Country group/region
    
    # Financial Metrics
    risque = Column(Integer, default=0, nullable=True)  # Risk rating
    fdi = Column(Float, default=0.0, nullable=True)  # Foreign direct investment
    
    # Tax Information
    tx_pfl = Column(Float, default=0.0, nullable=True)  # Capital gains tax rate
    
    def __repr__(self):
        return f"<Pays(code='{self.code}', nom='{self.nom}', risque={self.risque})>"
