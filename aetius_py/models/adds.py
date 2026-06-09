"""
Adds model - Application settings and configuration
"""
from datetime import datetime
from sqlalchemy import Column, String, Float, Date, Integer
from .base import BaseModel


class Adds(BaseModel):
    """
    Application settings and global configuration.
    Stores system-wide parameters like default directories, file paths, and settings.
    """
    __tablename__ = 'adds'
    
    # Application Configuration
    nom_app = Column(String(100), default='Aetius36', nullable=True)
    nom_importe = Column(String(100), default='Aetius35', nullable=True)
    
    # File & Directory Configuration
    nom_directory = Column(String(255), default='~/Finance/Aetius', nullable=False)
    fichier_aurum = Column(String(100), default='MetaAurum', nullable=True)
    fichier_quote = Column(String(100), default='quotes.csv', nullable=True)
    
    # Index Configuration
    idxref = Column(String(20), default='SXXR', nullable=True)
    
    # Dates
    ap_date_debut = Column(Date, nullable=False)
    date_ref = Column(Date, nullable=False)
    
    # Address
    addres1 = Column(String(255), nullable=True)
    
    # Export Configuration
    liste_var_export = Column(String(1000), nullable=False)
    
    # Financial Parameters
    rentab_f = Column(Float, default=0.04, nullable=False)  # Monthly return expectation
    rentab_m = Column(Float, default=0.08, nullable=False)  # Annual return expectation
    
    # Yahoo Finance Request Configuration
    request_y_prefixe = Column(String(255), default='http://download.finance.yahoo.com/d/quotes.csv?s=', nullable=True)
    request_y_suffixe = Column(String(255), default='&f=sl1d1t1c1ohgv&e=.csv', nullable=True)
    
    # Alternative Request Configuration
    request_alt_prefixe = Column(String(255), nullable=True)
    request_alt_suffixe = Column(String(255), nullable=True)
    
    # Result Fields
    resfloat1 = Column(Float, default=0.0, nullable=True)
    resint1 = Column(Integer, default=0, nullable=True)
    
    def __repr__(self):
        return f"<Adds(app='{self.nom_app}', dir='{self.nom_directory}')>"
