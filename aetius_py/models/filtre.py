"""
Filtre model - Data filtering configuration
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, Integer
from .base import BaseModel


class Filtre(BaseModel):
    """
    Filtering rules for securities and data.
    Used to apply consistent filter criteria across the application.
    """
    __tablename__ = 'filtre'
    
    # Filter Target
    entite = Column(String(50), nullable=True)  # Entity to filter
    variable = Column(String(50), nullable=True)  # Variable/field to filter on
    
    # Filter Criteria
    relation = Column(Integer, default=0, nullable=True)  # Relation type (0=eq, 1=gt, 2=lt, etc.)
    
    # Limit Values
    limite_float = Column(Float, default=0.0, nullable=True)
    limite_int = Column(Integer, default=0, nullable=True)
    limite_date = Column(Date, nullable=True)
    
    def __repr__(self):
        return f"<Filtre(entite='{self.entite}', variable='{self.variable}')>"
