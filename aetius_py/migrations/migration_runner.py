"""
Migration runner for database schema versioning
"""
import logging
import os
from datetime import datetime
from sqlalchemy import Table, Column, Integer, String, DateTime, MetaData

logger = logging.getLogger(__name__)


class MigrationRunner:
    """Manages and executes database migrations"""
    
    def __init__(self, db_manager):
        """
        Initialize migration runner
        
        Args:
            db_manager: DatabaseManager instance
        """
        self.db_manager = db_manager
        self.migrations_table = '__migrations'
        self._ensure_migrations_table()
    
    def _ensure_migrations_table(self):
        """Create migrations tracking table if it doesn't exist"""
        engine = self.db_manager.get_engine()
        metadata = MetaData()
        
        migrations = Table(
            self._migrations_table,
            metadata,
            Column('id', Integer, primary_key=True),
            Column('name', String(255), unique=True, nullable=False),
            Column('applied_at', DateTime, default=datetime.utcnow, nullable=False),
        )
        
        metadata.create_all(engine)
        logger.info("Migrations tracking table ensured")
    
    def get_applied_migrations(self) -> list:
        """Get list of already applied migrations"""
        engine = self.db_manager.get_engine()
        with engine.connect() as conn:
            try:
                result = conn.execute(
                    text(f"SELECT name FROM {self._migrations_table} ORDER BY applied_at")
                )
                return [row[0] for row in result]
            except Exception as e:
                logger.warning(f"Could not fetch applied migrations: {e}")
                return []
    
    def record_migration(self, migration_name: str):
        """Record that a migration has been applied"""
        SessionLocal = self.db_manager.get_session_maker()
        session = SessionLocal()
        try:
            session.execute(
                text(f"""
                    INSERT INTO {self._migrations_table} (name, applied_at)
                    VALUES (:name, :applied_at)
                """),
                {"name": migration_name, "applied_at": datetime.utcnow()}
            )
            session.commit()
            logger.info(f"Recorded migration: {migration_name}")
        except Exception as e:
            session.rollback()
            logger.error(f"Error recording migration: {e}")
            raise
        finally:
            session.close()
    
    def run_migrations(self, migrations_dir: str = './migrations'):
        """
        Run pending migrations from a directory
        
        Args:
            migrations_dir: Directory containing migration files
        """
        if not os.path.exists(migrations_dir):
            logger.warning(f"Migrations directory not found: {migrations_dir}")
            return
        
        applied = set(self.get_applied_migrations())
        migration_files = sorted([f for f in os.listdir(migrations_dir) 
                                if f.startswith('migration_') and f.endswith('.py')])
        
        for migration_file in migration_files:
            migration_name = migration_file[:-3]  # Remove .py
            
            if migration_name in applied:
                logger.info(f"Skipping already applied migration: {migration_name}")
                continue
            
            logger.info(f"Running migration: {migration_name}")
            self._execute_migration(os.path.join(migrations_dir, migration_file))
            self.record_migration(migration_name)
    
    def _execute_migration(self, migration_file: str):
        """Execute a single migration file"""
        # Import and execute the migration
        import importlib.util
        spec = importlib.util.spec_from_file_location("migration", migration_file)
        migration_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(migration_module)
        
        # Call the up() function with the db_manager
        if hasattr(migration_module, 'up'):
            migration_module.up(self.db_manager)
        else:
            raise ValueError(f"Migration {migration_file} does not define up() function")