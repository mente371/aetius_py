"""
ProtoSynPort model - Base class for portfolio lines
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, Integer, ForeignKey
from .base import BaseModel


class ProtoSynPort(BaseModel):
    """
    Base/parent class for portfolio positions.
    Contains common fields for both individual securities and synthetic portfolios.
    Uses joined table inheritance.
    """
    __tablename__ = 'proto_syn_port'
    
    # Foreign key to BaseModel's id for joined table inheritance
    id = Column(Integer, ForeignKey('proto_syn_port.id'), primary_key=True)
    
    # Inheritance type discriminator
    type = Column(String(50), nullable=False)
    __mapper_args__ = {
        'polymorphic_on': type,
        'polymorphic_identity': 'proto_syn_port'
    }
    
    # Position Data
    date = Column(Date, nullable=True)
    compte = Column(String(50), nullable=True)  # Account code
    sscompte = Column(String(50), nullable=True)  # Sub-account
    
    # Holdings
    quantite = Column(Float, default=0, nullable=True)  # Quantity held
    
    # Valuation
    devise = Column(String(3), nullable=True)  # Currency
    tx_devise = Column(Float, default=0, nullable=True)  # Exchange rate
    valorisation = Column(Float, default=0, nullable=True)  # Market valuation
    
    # Performance
    ecart_net_potent = Column(Float, default=0, nullable=True)  # Potential gain/loss
    
    def __repr__(self):
        return f"<ProtoSynPort(compte='{self.compte}', date='{self.date}')>"
