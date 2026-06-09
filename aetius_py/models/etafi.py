"""
Etafi model - Financial metrics for securities
Contains comprehensive financial data including balance sheet, income statement, 
cash flow, and valuation ratios
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, Text, ForeignKey, Integer, Boolean
from sqlalchemy.orm import relationship
from .base import BaseModel


class Etafi(BaseModel):
    """
    Financial metrics (Etafi = 'Etat Financier' in French).
    
    Contains comprehensive financial data for a security:
    - Income statement metrics
    - Balance sheet items
    - Cash flow statement
    - Valuation ratios
    - Risk metrics
    
    Each Etafi is linked to a Value (security) and represents data for a specific period.
    """
    __tablename__ = 'etafi'
    
    # ==================== Core Fields ====================
    type = Column(String(20), nullable=True)        # Type: NY (New Year), LY (Last Year), TY (This Year), etc.
    nom_fy = Column(String(100), default='A', nullable=False)  # Fiscal year name
    date_fy = Column(Date, nullable=False)          # Fiscal year end date
    devise = Column(String(4), default='EUR', nullable=False)  # Currency
    tx_devise = Column(Float, default=1, nullable=False)  # Exchange rate
    
    # ==================== Relationships ====================
    value_id = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)
    value_id_ly = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # Last Year
    value_id_ly2 = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # 2 Years ago
    value_id_moy = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # Average
    value_id_ny = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # Next Year
    value_id_ty = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # This Year
    value_id_var = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # Variance
    value_id_sel = Column(Integer, ForeignKey('value.id'), nullable=True, index=True)  # Selected
    
    # ==================== Income Statement ====================
    revenue = Column(Float, nullable=True)          # Total revenue/sales
    ca = Column(Float, nullable=True)               # Chiffre d'affaires (CA)
    ebitda = Column(Float, nullable=True)           # EBITDA
    res_op = Column(Float, nullable=True)           # Operating result
    ni = Column(Float, nullable=True)               # Net income
    eps = Column(Float, nullable=True)              # Earnings per share (transient)
    
    # ==================== Balance Sheet ====================
    ta = Column(Float, nullable=True)               # Total assets (transient)
    fa = Column(Float, nullable=True)               # Fixed assets
    fa_immat = Column(Float, nullable=True)         # Intangible fixed assets
    se = Column(Float, nullable=True)               # Shareholders' equity
    ci = Column(Float, nullable=True)               # Current assets
    cl = Column(Float, nullable=True)               # Current liabilities
    ncl = Column(Float, nullable=True)              # Non-current liabilities
    
    # Debt metrics
    cl_debt = Column(Float, nullable=True)          # Current debt
    ncl_debt = Column(Float, nullable=True)         # Non-current debt
    net_debt = Column(Float, nullable=True)         # Net debt (total debt - cash) (transient)
    
    # ==================== Cash Flow ====================
    ocf = Column(Float, nullable=True)              # Operating cash flow
    ocfps = Column(Float, nullable=True)            # Operating cash flow per share (transient)
    fcf = Column(Float, nullable=True)              # Free cash flow (transient)
    fcfy = Column(Float, nullable=True)             # Free cash flow / yield (transient)
    fcfyrb = Column(Float, nullable=True)           # FCF yield rebased (transient)
    capex = Column(Float, nullable=True)            # Capital expenditure
    capex_ebitda = Column(Float, nullable=True)     # Capex / EBITDA ratio (transient)
    
    # ==================== Dividend Data ====================
    divbrut = Column(Float, nullable=True)          # Gross dividend
    divnet = Column(Float, nullable=True)           # Net dividend (transient)
    payoutratio = Column(Float, nullable=True)      # Payout ratio (transient)
    
    # ==================== Enterprise Value ====================
    ev = Column(Float, nullable=True)               # Enterprise value (transient)
    mva = Column(Float, nullable=True)              # Market value added (transient)
    nta = Column(Float, nullable=True)              # Net tangible assets (transient)
    nav = Column(Float, nullable=True)              # Net asset value (transient)
    
    # ==================== Valuation Ratios ====================
    per = Column(Float, nullable=True)              # Price-to-Earnings ratio (transient)
    pbr = Column(Float, nullable=True)              # Price-to-Book ratio (transient)
    pnta = Column(Float, nullable=True)             # Price-to-NTA ratio (transient)
    ev_ebitda = Column(Float, nullable=True)        # EV/EBITDA (transient)
    evnopat = Column(Float, nullable=True)          # EV/NOPAT (transient)
    pocf = Column(Float, nullable=True)             # Price-to-OCF ratio (transient)
    
    # ==================== Profitability Ratios ====================
    roe = Column(Float, nullable=True)              # Return on Equity (transient)
    roa = Column(Float, nullable=True)              # Return on Assets (transient)
    roic = Column(Float, nullable=True)             # Return on Invested Capital
    roce = Column(Float, nullable=True)             # Return on Capital Employed (transient)
    roeci = Column(Float, nullable=True)            # ROE on Invested Capital
    rend = Column(Float, nullable=True)             # Dividend yield (transient)
    
    # ==================== Leverage & Solvency ====================
    gearing = Column(Float, nullable=True)          # Gearing ratio (debt/equity) (transient)
    alev = Column(Float, nullable=True)             # Asset leverage (transient)
    curratio = Column(Float, nullable=True)         # Current ratio (transient)
    crr = Column(Float, nullable=True)              # Cash reserves ratio (transient)
    
    # ==================== Interest & Taxes ====================
    interest = Column(Float, nullable=True)         # Interest expense
    taxes = Column(Float, nullable=True)            # Total taxes
    taxeff = Column(Float, nullable=True)           # Effective tax rate (transient)
    taxe_pfl = Column(Float, nullable=True)         # PFL tax provision
    
    # ==================== Share Data ====================
    nos = Column(Float, nullable=True)              # Number of shares
    
    # ==================== Advanced Metrics ====================
    wacc = Column(Float, nullable=True)             # Weighted average cost of capital (transient)
    dcf = Column(Float, nullable=True)              # Discounted cash flow valuation (transient)
    beta = Column(Float, default=1, nullable=False) # Beta (systematic risk)
    ltgrowth = Column(Float, nullable=True)         # Long-term growth rate (transient)
    
    # EVA (Economic Value Added)
    eva = Column(Float, nullable=True)              # Economic value added
    impl_geva = Column(Float, nullable=True)        # Implied EVA (transient)
    
    # Amortization & Depreciation
    amort = Column(Float, nullable=True)            # Amortization
    arr = Column(Float, nullable=True)              # Accumulated depreciation (transient)
    
    # Operational metrics
    ic = Column(Float, nullable=True)               # Invested capital (transient)
    rci = Column(Float, nullable=True)              # Return on capital invested (transient)
    rc = Column(Float, nullable=True)               # Return on capital (transient)
    ro = Column(Float, nullable=True)               # Return on operations (transient)
    
    # ==================== Performance Indicators ====================
    mba = Column(Float, nullable=True)              # Margin on bad assets
    mie = Column(Float, nullable=True)              # Margin on invested equity
    mip = Column(Float, nullable=True)              # Margin on invested profit
    
    # Growth metrics
    rona = Column(Float, nullable=True)             # Return on new assets (transient)
    r_score = Column(Float, nullable=True)          # R score (transient)
    t_score = Column(Float, nullable=True)          # T score
    v_score = Column(Float, nullable=True)          # V score (transient)
    
    # ==================== Operational Ratios ====================
    ca_cash = Column(Float, nullable=True)          # Current assets / cash
    poro = Column(Float, nullable=True)             # Price to operating result (transient)
    potg = Column(Float, nullable=True)             # Price to tangible assets (transient)
    op_lev = Column(Float, nullable=True)           # Operating leverage
    
    # ==================== Comments & Markers ====================
    comment1 = Column(Text, nullable=True)          # Primary comment
    comment2 = Column(Text, nullable=True)          # Secondary comment
    marqueur = Column(String(50), nullable=True)    # Marker/tag
    inclus = Column(Boolean, nullable=True)         # Included flag
    
    # ==================== Risk Metrics ====================
    dr = Column(Float, nullable=True)               # Dividend risk
    te = Column(Float, nullable=True)               # Tax exposure (transient)
    tle = Column(Float, nullable=True)              # Tax loss exposure (transient)
    
    # Additional reserved fields
    res1 = Column(Float, nullable=True)
    res_f1 = Column(Float, nullable=True)
    res_f2 = Column(Float, nullable=True)
    res_f3 = Column(Float, nullable=True)
    rest_rans1 = Column(Float, nullable=True)       # Transient result
    tc = Column(Float, nullable=True)               # (transient)
    
    # Relationships - viewonly=True to avoid backref conflict with Value.etafis
    value = relationship('Value', foreign_keys=[value_id], viewonly=True)
    
    def __repr__(self):
        return f"<Etafi(type='{self.type}', fy='{self.nom_fy}', eps={self.eps})>"
    
    def get_profitability(self) -> dict:
        """Get profitability metrics"""
        return {
            'roe': self.roe,
            'roa': self.roa,
            'roic': self.roic,
            'roce': self.roce,
        }
    
    def get_valuation(self) -> dict:
        """Get valuation ratios"""
        return {
            'per': self.per,
            'pbr': self.pbr,
            'ev_ebitda': self.ev_ebitda,
            'pnta': self.pnta,
        }
