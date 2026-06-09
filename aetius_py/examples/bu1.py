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



if __name__ == '__main__':
    print("=" * 60)
    print("Aetius Database - Basic Usage Examples")
    print("=" * 60)
    
    print("\n[Example 1] Creating a country...")
    example_1_create_country()
    
    print("\n" + "=" * 60)
    print("Example completed successfully!")
    print("=" * 60)