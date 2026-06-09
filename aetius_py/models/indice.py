"""
Indice model - Market indices
"""
from sqlalchemy import Column, String, Boolean
from .base import BaseModel


class Indice(BaseModel):
    """
    Market indices like S&P 500, DAX, etc.
    Tracks index metadata for market analysis.
    """
    __tablename__ = 'indice'
    
    # Index Identification
    sigle = Column(String(10), nullable=False, unique=True, index=True)  # Index ticker
    nom = Column(String(100), nullable=False)
    
    # Index Details
    code_y = Column(String(20), nullable=False)  # Yahoo Finance code
    descrip = Column(String(255), nullable=True)  # Description
    
    # Geography & Classification
    zgeo = Column(String(20), nullable=False)  # Geographic zone
    devise = Column(String(3), nullable=True)  # Base currency
    
    # Flags
    bnr = Column(Boolean, default=False, nullable=True)  # Benchmark flag
    
    def __repr__(self):
        return f"<Indice(sigle='{self.sigle}', nom='{self.nom}')>"
