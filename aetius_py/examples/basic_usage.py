"""
Basic usage examples for Aetius database and models
"""
import logging
from datetime import datetime, date
from aetius_py.database import init_database, get_session
from aetius_py.models import Pays, Value, Etafi, Mouvement, LignePort

# Configure logging
logging.basicConfig(level=logging.INFO)

def example_1_create_country():
    """Example 1: Create a country"""
    db = init_database(db_url='sqlite:///./aetius_example.db')
    
    with db.session_scope() as session:
        # Create a new country
        france = Pays(
            code='FR',
            name='France',
            risk_premium=0.5,
            notes='Western European country'
        )
        session.add(france)
        print("✓ Created country: France")

def example_2_create_security():
    """Example 2: Create a security (Value)"""
    db = init_database(db_url='sqlite:///./aetius_example.db')
    
    with db.session_scope() as session:
        # Create a new security
        apple = Value(
            code='AAPL',
            nom='Apple Inc.',
            nom_complet='Apple Incorporated',
            devise='USD',
            cours=150.25,
            secteur='Technology',
            groupe='Large Cap',
            cap=2500000000000.0,  # $2.5 trillion
            per=28.5,
            pbr=48.2,
            dttp=0.005,  # 0.5% dividend yield
        )
        session.add(apple)
        print("✓ Created security: AAPL (Apple)")

def example_3_create_financial_metrics():
    """Example 3: Create financial metrics for a security"""
    db = init_database(db_url='sqlite:///./aetius_example.db')
    
    with db.session_scope() as session:
        # Get existing security or create new one
        value = session.query(Value).filter_by(code='AAPL').first()
        
        if value:
            # Create Etafi (financial metrics) for this value
            etafi = Etafi(
                type='NY',
                nom_fy='FY2023',
                date_fy=date(2023, 9, 30),
                devise='USD',
                value_id=value.id,
                # Income statement
                revenue=394328000000.0,  # $394.3B
                ebitda=130541000000.0,   # $130.5B
                ni=96995000000.0,        # $97B net income
                eps=6.05,
                # Balance sheet
                ta=352755000000.0,       # Total assets
                se=63090000000.0,        # Shareholders' equity
                # Ratios
                roe=0.1537,              # 15.37% ROE
                roa=0.2748,              # 27.48% ROA
                roic=0.2098,             # 20.98% ROIC
                per=28.5,
                pbr=48.2,
                wacc=0.065,              # 6.5% WACC
            )
            session.add(etafi)
            print("✓ Created Etafi (financial metrics) for AAPL")
        else:
            print("✗ Security AAPL not found")

def example_4_create_transaction():
    """Example 4: Record a transaction (Mouvement)"""
    db = init_database(db_url='sqlite:///./aetius_example.db')
    
    with db.session_scope() as session:
        # Get existing security
        value = session.query(Value).filter_by(code='AAPL').first()
        
        if value:
            # Create a buy transaction
            transaction = Mouvement(
                value_id=value.id,
                code='AAPL',
                compte='Main Portfolio',
                type_mv='BUY',
                etat='CONFIRMED',
                date=date(2024, 1, 15),
                quantite=10.0,
                pu_net=150.25,
                montant_net=1502.50,
                frais_ht=9.99,
                devise='USD',
                libelle1='Purchase of Apple shares',
            )
            session.add(transaction)
            print("✓ Created transaction: BUY 10 AAPL @ $150.25")
        else:
            print("✗ Security AAPL not found")

def example_5_create_portfolio_line():
    """Example 5: Create a portfolio holding (LignePort)"""
    db = init_database(db_url='sqlite:///./aetius_example.db')
    
    with db.session_scope() as session:
        # Get existing security
        value = session.query(Value).filter_by(code='AAPL').first()
        
        if value:
            # Create portfolio line
            holding = LignePort(
                value_id=value.id,
                code='AAPL',
                libelle1='Apple Inc.',
                quantite=10.0,
                pu_achat_net=150.25,
                cours=155.50,  # Current price
                cout_total=1502.50,
                valeur_totale=1555.0,
                etat='ACTIVE',
            )
            session.add(holding)
            pl = holding.calculate_unrealized_pl()
            pl_pct = holding.calculate_unrealized_pl_pct()
            print(f"✓ Created portfolio line: 10 AAPL (P&L: ${pl:.2f}, {pl_pct:.2f}%)")
        else:
            print("✗ Security AAPL not found")

def example_6_query_data():
    """Example 6: Query data from database"""
    db = init_database(db_url='sqlite:///./aetius_example.db')
    
    with db.session_scope() as session:
        # Query all securities in Technology sector
        tech_values = session.query(Value).filter_by(secteur='Technology').all()
        print(f"\n✓ Found {len(tech_values)} securities in Technology sector:")
        for v in tech_values:
            print(f"  - {v.code}: {v.nom} (Price: ${v.cours})")
        
        # Query all portfolio holdings
        holdings = session.query(LignePort).all()
        print(f"\n✓ Found {len(holdings)} portfolio holdings:")
        for h in holdings:
            pl = h.calculate_unrealized_pl()
            print(f"  - {h.code}: {h.quantite} shares (Market Value: ${h.get_market_value():.2f}, P&L: ${pl:.2f})")


if __name__ == '__main__':
    print("=" * 60)
    print("Aetius Database - Basic Usage Examples")
    print("=" * 60)
    
    print("\n[Example 1] Creating a country...")
    example_1_create_country()
    
    print("\n[Example 2] Creating a security...")
    example_2_create_security()
    
    print("\n[Example 3] Creating financial metrics...")
    example_3_create_financial_metrics()
    
    print("\n[Example 4] Creating a transaction...")
    example_4_create_transaction()
    
    print("\n[Example 5] Creating a portfolio holding...")
    example_5_create_portfolio_line()
    
    print("\n[Example 6] Querying data...")
    example_6_query_data()
    
    print("\n" + "=" * 60)
    print("Examples completed successfully!")
    print("=" * 60)