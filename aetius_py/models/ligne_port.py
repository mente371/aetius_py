"""
LignePort model - Individual portfolio line item
"""
from sqlalchemy import Column, String, Float, Integer, ForeignKey
from .proto_syn_port import ProtoSynPort


class LignePort(ProtoSynPort):
    """
    Individual security/line in a portfolio.
    Represents a specific holding with its performance metrics.
    """
    __tablename__ = 'ligne_port'
    
    # Foreign key to parent table
    id = Column(Integer, ForeignKey('proto_syn_port.id'), primary_key=True)
    
    __mapper_args__ = {
        'polymorphic_identity': 'ligne_port'
    }
    
    # Security Info
    code = Column(String(20), default='NewCode', nullable=False, index=True)  # Security code
    libelle1 = Column(String(100), nullable=True)  # Security name
    libelle2 = Column(String(100), nullable=True)  # Secondary name
    
    # Pricing & Status
    cours = Column(Float, default=0, nullable=True)  # Current price
    etat = Column(String(50), nullable=True)  # Status (active, closed, etc.)
    
    # Performance Metrics
    paunet = Column(Float, default=0, nullable=True)  # Average net price
    varjp = Column(Float, default=0, nullable=True)  # Daily variation %
    plusvalpot = Column(Float, default=0, nullable=True)  # Potential gain
    ecartu = Column(Float, default=0, nullable=True)  # Spread/gap
    
    def __repr__(self):
        return f"<LignePort(code='{self.code}', libelle='{self.libelle1}')>"
