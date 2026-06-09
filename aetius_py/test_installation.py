"""
Installation verification script
Run this to test that everything is set up correctly
"""

import sys
import os


def test_imports():
    """Test that all modules can be imported"""
    print("Testing imports...")
    try:
        from aetius_py.database import init_database, get_session, DatabaseManager
        print("  ✓ database module")
    except ImportError as e:
        print(f"  ✗ database module: {e}")
        return False
    
    try:
        from aetius_py.models import (
            BaseModel, Pays, Value, Etafi, Mouvement, LignePort
        )
        print("  ✓ models module")
    except ImportError as e:
        print(f"  ✗ models module: {e}")
        return False
    
    try:
        from aetius_py.migrations import MigrationRunner
        print("  ✓ migrations module")
    except ImportError as e:
        print(f"  ✗ migrations module: {e}")
        return False
    
    return True


def test_database_creation():
    """Test that we can create and use a database"""
    print("\nTesting database creation...")
    try:
        from aetius_py.database import init_database
        from aetius_py.models import Value, Pays
        
        # Create in-memory database for testing
        db = init_database(db_url='sqlite:///:memory:')
        print("  ✓ Database initialized")
        
        # Test session creation
        with db.session_scope() as session:
            print("  ✓ Session created")
            
            # Test creating an object
            test_country = Pays(code='US', name='United States')
            session.add(test_country)
            print("  ✓ Object creation")
        
        # Test querying
        with db.session_scope() as session:
            result = session.query(Pays).filter_by(code='US').first()
            if result:
                print(f"  ✓ Query successful: {result.name}")
            else:
                print("  ✗ Query returned no results")
                return False
        
        return True
    except Exception as e:
        print(f"  ✗ Database test failed: {e}")
        import traceback
        traceback.print_exc()
        return False


def main():
    """Run all tests"""
    print("=" * 60)
    print("Aetius Installation Verification")
    print("=" * 60)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
    
    # Test database
    if not test_database_creation():
        all_passed = False
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✓ All tests passed! Installation successful!")
        print("=" * 60)
        print("\nYou can now run:")
        print("  python3 aetius_py/examples/basic_usage.py")
        return 0
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print("=" * 60)
        return 1


if __name__ == '__main__':
    sys.exit(main())