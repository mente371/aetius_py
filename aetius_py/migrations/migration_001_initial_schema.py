"""
Migration 001: Initial database schema

Creates all base tables:
- pays (countries)
- value (securities)
- etafi (financial metrics)
- mouvement (transactions)
- ligne_port (portfolio lines)
- SynPort
- Quote
- ProtoSynPort
- Indice
"""
import logging

logger = logging.getLogger(__name__)


def up(db_manager):
    """
    Apply migration: Create initial schema
    
    Args:
        db_manager: DatabaseManager instance
    """
    logger.info("Running migration_001: Initial schema creation")
    
    # Create all tables
    db_manager.create_all_tables()
    
    logger.info("Initial schema created successfully")
    logger.info("Tables created:")
    logger.info("  - pays")
    logger.info("  - value")
    logger.info("  - etafi")
    logger.info("  - mouvement")
    logger.info("  - ligne_port")
    logger.info("  - synport")
    logger.info("  - quote")
    logger.info("  - protosynport")
    logger.info("  - indice")


def down(db_manager):
    """
    Rollback migration: Drop all tables
    
    Args:
        db_manager: DatabaseManager instance
    """
    logger.warning("Rolling back migration_001: Dropping all tables")
    db_manager.drop_all_tables()
    logger.info("All tables dropped")