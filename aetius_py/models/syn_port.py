"""
SynPort model - Synthetic portfolio metrics
"""
from sqlalchemy import Column, String, Float
from .ligne_port import LignePort


class SynPort(LignePort):
    """
    Synthetic portfolio with statistical metrics.
    Extends LignePort with risk and performance analysis metrics.
    """
    __tablename__ = 'syn_port'
    __mapper_args__ = {
        'polymorphic_identity': 'syn_port'
    }
    
    # Fund Specifics
    nbparts = Column(Float, default=0, nullable=True)  # Number of shares/units
    nav = Column(Float, default=0, nullable=True)  # Net asset value
    
    # Risk Metrics
    beta = Column(Float, default=0, nullable=True)  # Beta (systematic risk)
    sigma = Column(Float, default=0, nullable=True)  # Volatility/standard deviation
    q_sigma = Column(Float, default=0, nullable=True)  # Annualized sigma
    corr = Column(Float, default=0, nullable=True)  # Correlation coefficient
    
    # Performance Ratios
    rs = Column(Float, default=0, nullable=True)  # R-squared
    rs_adjusted = Column(Float, default=0, nullable=True)  # Adjusted R-squared
    sharpe_rap = Column(Float, default=0, nullable=True)  # Sharpe ratio
    treynor_rap = Column(Float, default=0, nullable=True)  # Treynor ratio
    m2_rap = Column(Float, default=0, nullable=True)  # M-squared ratio
    
    # Variation Metrics
    var_dr = Column(Float, default=0, nullable=True)  # Daily VaR (value at risk)
    var_drann = Column(Float, default=0, nullable=True)  # Annualized VaR
    
    # Result Fields
    resf1 = Column(Float, default=0.0, nullable=True)  # Result field 1
    resf2 = Column(Float, default=0.0, nullable=True)  # Result field 2
    
    def __repr__(self):
        return f"<SynPort(code='{self.code}', nav={self.nav}, sigma={self.sigma})>"
