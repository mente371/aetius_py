"""
Value model - Core security/stock entity
Represents stocks, ETFs, funds, or other tradeable securities
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Integer, Date, Text, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel


class Value(BaseModel):
    """
    Represents a tradeable security (stock, ETF, fund, etc.)
    """
    __tablename__ = 'value'
    
    # ==================== Identification ====================
    code = Column(String(20), unique=True, nullable=False, index=True)
    nom = Column(String(100), nullable=False)
    nom_complet = Column(String(255), nullable=True)
    code_alt = Column(String(20), nullable=True)  # Alternative code
    code_se = Column(String(20), nullable=True)   # Stock exchange code
    code_y = Column(String(20), nullable=True)    # Yahoo Finance code
    
    # ==================== Pricing & Currency ====================
    devise = Column(String(3), default='EUR', nullable=False)
    cours = Column(Float, default=0, nullable=False)  # Current price
    cours_boy = Column(Float, nullable=True)  # Beginning of year price
    
    # ==================== Classification ====================
    secteur = Column(String(50), nullable=True, index=True)  # Sector
    groupe = Column(String(50), nullable=True, index=True)   # Group/industry
    
    # ==================== Market Data ====================
    cap = Column(Float, nullable=True)  # Market capitalization
    ema20 = Column(Float, nullable=True)  # 20-day EMA
    
    # ==================== Valuation Metrics ====================
    dttp = Column(Float, nullable=True)  # DTTP metric 1
    dttp2 = Column(Float, nullable=True)  # DTTP metric 2
    eer = Column(Float, nullable=True)  # Equity earning ratio
    per = Column(Float, nullable=True)  # Price-to-Earnings
    pbr = Column(Float, nullable=True)  # Price-to-Book
    pemoyci = Column(Float, nullable=True)  # Average P/E
    
    # ==================== Performance Metrics ====================
    varjp = Column(Float, nullable=True)  # Daily variation %
    tp = Column(Float, nullable=True)  # Target price 1
    tp2 = Column(Float, nullable=True)  # Target price 2
    tp3 = Column(Float, nullable=True)  # Target price 3
    tp4 = Column(Float, nullable=True)  # Target price 4
    tr4 = Column(Float, nullable=True)  # Return target 4
    trc4 = Column(Float, nullable=True)  # Return target corrected 4
    
    # CAGR (Compound Annual Growth Rate)
    cagr_nav = Column(Float, nullable=True)  # CAGR on NAV
    cagr_div = Column(Float, nullable=True)  # CAGR on dividends
    
    # ==================== Risk Metrics ====================
    lev_score = Column(Float, nullable=True)  # Leverage score
    lev_score2 = Column(Float, nullable=True)  # Alternative leverage score
    impl_n = Column(Float, nullable=True)  # Implied metric N (transient)
    
    # ==================== Scoring Systems ====================
    n1_score = Column(Float, nullable=True)  # Score 1
    n2_score = Column(Float, nullable=True)  # Score 2
    n3_score = Column(Float, nullable=True)  # Score 3
    zlato_score = Column(Integer, default=0, nullable=True)  # Zlato score
    
    # ==================== Internal Metrics ====================
    res1 = Column(Float, nullable=True)  # Result field 1
    res2 = Column(Float, nullable=True)  # Result field 2
    sel1 = Column(Boolean, nullable=True)  # Selection flag
    varf1 = Column(Float, nullable=True)  # Variation field 1
    varf2 = Column(Float, nullable=True)  # Variation field 2
    mar_q_int = Column(Integer, default=1, nullable=True)  # Internal marker
    
    # ==================== Markers & Comments ====================
    marqueur = Column(String(50), nullable=True)  # Primary marker
    marqueur2 = Column(String(50), nullable=True)  # Secondary marker
    comment_e = Column(Text, nullable=True)  # Comment E
    comment_g = Column(Text, nullable=True)  # Comment G
    comment_x = Column(Text, nullable=True)  # Comment X
    
    # ==================== Dates ====================
    date_revue = Column(Date, nullable=True)  # Review date
    
    # ==================== Relationships ====================
    etafis = relationship('Etafi', foreign_keys='Etafi.value_id', cascade='all, delete-orphan', backref='value_main')
    quote = relationship('Quote', uselist=False, foreign_keys='Quote.value_id', cascade='all, delete-orphan', backref='value_quote')
    
    def __repr__(self):
        return f"<Value(code='{self.code}', nom='{self.nom}', cours={self.cours})>"
    
    def get_sector(self) -> str:
        """Get the sector for this value"""
        return self.secteur or "Unclassified"
    
    def get_price(self) -> float:
        """Get current price with fallback"""
        return self.cours if self.cours is not None else 0.0
    
    def has_scores(self) -> bool:
        """Check if value has any assigned scores"""
        return any([
            self.n1_score is not None,
            self.n2_score is not None,
            self.n3_score is not None,
            self.zlato_score is not None
        ])
