#!/usr/bin/env python3
"""
Basic usage example for Aetius Python3 package
Demonstrates creating and querying financial data
"""

import os
from datetime import datetime, date
from aetius_py.database import init_database, get_session
from aetius_py.models import (
    Value, Etafi, Mouvement, Compte, Devise, Pays,
    Indice, Quote, LignePort, FixingGold
)

# Set up database
DB_FILE = 'aetius_example.db'
DB_URL = f'sqlite:///{os.path.abspath(DB_FILE)}'

# Remove old database if it exists (for clean start)
if os.path.exists(DB_FILE):
    os.remove(DB_FILE)
    print(f"Cleared existing database: {DB_FILE}")

# Initialize database with proper SQLite URL format
init_database(db_url=DB_URL)
print(f"✓ Database initialized at: {DB_URL}\n")

# Get a session
session = get_session()

try:
    # ==================== Create Reference Data ====================
    print("=" * 60)
    print("Creating Reference Data")
    print("=" * 60)
    
    # Add currencies
    eur = Devise(code='EUR', taux=1.0)
    usd = Devise(code='USD', taux=1.10)
    gbp = Devise(code='GBP', taux=1.27)
    session.add_all([eur, usd, gbp])
    print("✓ Added currencies: EUR, USD, GBP")
    
    # Add countries
    france = Pays(code='FR', nom='France', groupe='Europe', risque=1, tx_pfl=0.15)
    usa = Pays(code='US', nom='United States', groupe='Americas', risque=1, tx_pfl=0.20)
    uk = Pays(code='GB', nom='United Kingdom', groupe='Europe', risque=1, tx_pfl=0.20)
    session.add_all([france, usa, uk])
    print("✓ Added countries: FR, US, GB")
    
    # Add market indices
    sp500 = Indice(
        sigle='SPX',
        nom='S&P 500',
        code_y='^GSPC',
        zgeo='USA',
        devise='USD',
        bnr=True
    )
    dax = Indice(
        sigle='DAX',
        nom='DAX',
        code_y='^GDAXI',
        zgeo='Europe',
        devise='EUR',
        bnr=True
    )
    session.add_all([sp500, dax])
    print("✓ Added indices: S&P 500, DAX")
    
    session.commit()
    print()
    
    # ==================== Create Account ====================
    print("=" * 60)
    print("Creating Account")
    print("=" * 60)
    
    compte = Compte(
        code='ACC001',
        nom='My Investment Portfolio',
        devise='EUR',
        seuil=7.95,
        frais_ht=0.0025,
        inclus=True
    )
    session.add(compte)
    session.commit()
    print(f"✓ Created account: {compte.nom}")
    print()
    
    # ==================== Create Securities ====================
    print("=" * 60)
    print("Creating Securities")
    print("=" * 60)
    
    # Apple Inc.
    apple = Value(
        code='AAPL',
        nom='Apple Inc.',
        nom_complet='Apple Incorporated',
        devise='USD',
        cours=195.50,
        secteur='Technology',
        groupe='Hardware',
        cap=3200000000000,
        per=25.5,
        pbr=45.2,
        n1_score=8.5,
        n2_score=7.9,
        zlato_score=2
    )
    
    # Microsoft Corp.
    microsoft = Value(
        code='MSFT',
        nom='Microsoft Corporation',
        devise='USD',
        cours=425.75,
        secteur='Technology',
        groupe='Software',
        cap=3150000000000,
        per=35.2,
        pbr=15.8,
        n1_score=8.2,
        n2_score=8.1,
        zlato_score=2
    )
    
    # Nestlé
    nestle = Value(
        code='NSRGY',
        nom='Nestlé S.A.',
        devise='EUR',
        cours=89.30,
        secteur='Consumer Staples',
        groupe='Food & Beverage',
        cap=310000000000,
        per=22.1,
        pbr=5.9,
        n1_score=7.1,
        zlato_score=1
    )
    
    session.add_all([apple, microsoft, nestle])
    session.commit()
    print(f"✓ Created securities: {apple.nom}, {microsoft.nom}, {nestle.nom}")
    print()
    
    # ==================== Create Financial Data ====================
    print("=" * 60)
    print("Creating Financial Data (Etafi)")
    print("=" * 60)
    
    apple_fy2024 = Etafi(
        value_id=apple.id,
        type='LY',
        nom_fy='FY2024',
        date_fy=date(2024, 9, 30),
        devise='USD',
        tx_devise=1.10,
        revenue=391035000000,
        ebitda=114318000000,
        ni=93736000000,
        eps=5.89,
        se=73812000000,
        per=25.5,
        pbr=45.2,
        roe=0.127,
        roa=0.104,
        beta=1.2
    )
    
    session.add(apple_fy2024)
    session.commit()
    print(f"✓ Created financial data for {apple.nom}")
    print()
    
    # ==================== Create Transactions ====================
    print("=" * 60)
    print("Creating Transactions (Mouvements)")
    print("=" * 60)
    
    # Buy Apple
    buy_apple = Mouvement(
        code='TRX001',
        type_mv='ACH',  # Buy
        etat='E',  # Entered
        date=date(2024, 1, 15),
        compte='ACC001',
        libelle1='Apple Inc.',
        quantite=50,
        pubrut=195.50,
        punet=195.50,
        montantbrut=9775.00,
        montantnet=9775.00,
        devise='USD',
        tx_devise=1.10
    )
    
    # Buy Microsoft
    buy_msft = Mouvement(
        code='TRX002',
        type_mv='ACH',
        etat='E',
        date=date(2024, 2, 20),
        compte='ACC001',
        libelle1='Microsoft Corporation',
        quantite=30,
        pubrut=425.75,
        punet=425.75,
        montantbrut=12772.50,
        montantnet=12772.50,
        devise='USD',
        tx_devise=1.10
    )
    
    # Dividend from Apple
    div_apple = Mouvement(
        code='TRX003',
        type_mv='DIV',  # Dividend
        etat='E',
        date=date(2024, 3, 10),
        compte='ACC001',
        libelle1='Apple Inc. - Dividend',
        quantite=50,
        pubrut=0.24,
        montantbrut=12.00,
        montantnet=12.00,
        devise='USD',
        tx_devise=1.10
    )
    
    session.add_all([buy_apple, buy_msft, div_apple])
    session.commit()
    print(f"✓ Created transactions: 2 purchases, 1 dividend")
    print()
    
    # ==================== Create Price Quotes ====================
    print("=" * 60)
    print("Creating Historical Price Quotes")
    print("=" * 60)
    
    quote1 = Quote(
        value_id=apple.id,
        code='AAPL',
        date=date(2024, 6, 1),
        ouverture=192.50,
        plushaut=196.75,
        plusbas=192.25,
        cours=195.50,
        volume=52000000,
        varj=1.55
    )
    
    quote2 = Quote(
        value_id=apple.id,
        code='AAPL',
        date=date(2024, 6, 2),
        ouverture=195.75,
        plushaut=198.50,
        plusbas=194.90,
        cours=197.25,
        volume=48000000,
        varj=0.89
    )
    
    session.add_all([quote1, quote2])
    session.commit()
    print(f"✓ Created price quotes for {apple.nom}")
    print()
    
    # ==================== Create Portfolio Line ====================
    print("=" * 60)
    print("Creating Portfolio Line (LignePort)")
    print("=" * 60)
    
    ligne = LignePort(
        date=date(2024, 6, 1),
        compte='ACC001',
        code='AAPL',
        libelle1='Apple Inc.',
        quantite=50,
        devise='USD',
        tx_devise=1.10,
        cours=195.50,
        valorisation=9775.00,
        paunet=195.50,
        varjp=1.55,
        plusvalpot=100.00
    )
    
    session.add(ligne)
    session.commit()
    print(f"✓ Created portfolio line for {ligne.libelle1}")
    print()
    
    # ==================== Query Data ====================
    print("=" * 60)
    print("Querying Data")
    print("=" * 60)
    
    # Query all securities
    values = session.query(Value).all()
    print(f"\n📊 Securities ({len(values)} found):")
    for v in values:
        print(f"  • {v.code}: {v.nom} @ ${v.cours} ({v.secteur})")
    
    # Query high-scoring values
    print(f"\n⭐ High-Scoring Securities (score >= 8.0):")
    high_score = session.query(Value).filter(Value.n1_score >= 8.0).all()
    for v in high_score:
        print(f"  • {v.code}: Score={v.n1_score}")
    
    # Query transactions
    transactions = session.query(Mouvement).all()
    print(f"\n💰 Transactions ({len(transactions)} found):")
    for trx in transactions:
        print(f"  • {trx.date}: {trx.type_mv} - {trx.libelle1} ({trx.quantite} units)")
    
    # Query portfolio lines
    portfolio = session.query(LignePort).all()
    print(f"\n📈 Portfolio Lines ({len(portfolio)} found):")
    for lp in portfolio:
        print(f"  • {lp.code}: {lp.quantite} units @ ${lp.cours} = ${lp.valorisation}")
    
    # Query price quotes
    quotes = session.query(Quote).all()
    print(f"\n📉 Price Quotes ({len(quotes)} found):")
    for q in quotes:
        print(f"  • {q.date} - {q.code}: Open=${q.ouverture} High=${q.plushaut} Low=${q.plusbas} Close=${q.cours}")
    
    print("\n" + "=" * 60)
    print("✅ Basic Usage Example Completed Successfully!")
    print("=" * 60)
    print(f"\nDatabase: {DB_FILE}")
    print(f"Total records: Values={len(values)}, Transactions={len(transactions)}, Quotes={len(quotes)}")

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
    session.rollback()

finally:
    session.close()
    print("\n✓ Database session closed")
