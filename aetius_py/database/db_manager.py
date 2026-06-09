"""
Database management module
Handles SQLite connections, sessions, and initialization
"""
import logging
import os
from contextlib import contextmanager
from sqlalchemy import create_engine, event, text
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import StaticPool

# Import models
from ..models import BaseModel, Pays, Value, Etafi, Mouvement, LignePort

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages database connections and operations"""
    
    def __init__(self, db_url: str = 'sqlite:///./aetius.db', echo: bool = False):
        """
        Initialize database manager
        
        Args:
            db_url: Database URL (sqlite:/// for file-based, sqlite:///:memory: for in-memory)
            echo: If True, log all SQL statements
        """
        self.db_url = db_url
        self.echo = echo
        self._engine = None
        self._session_maker = None
    
    def init_engine(self):
        """Initialize the SQLAlchemy engine"""
        if self._engine is not None:
            return self._engine
        
        # SQLite-specific setup
        if self.db_url.startswith('sqlite'):
            # For in-memory databases
            if ':memory:' in self.db_url:
                self._engine = create_engine(
                    self.db_url,
                    echo=self.echo,
                    connect_args={'check_same_thread': False},
                    poolclass=StaticPool
                )
            else:
                self._engine = create_engine(
                    self.db_url,
                    echo=self.echo,
                    connect_args={'check_same_thread': False}
                )
            
            # Enable foreign key support in SQLite
            @event.listens_for(self._engine, "connect")
            def set_sqlite_pragma(dbapi_connection, connection_record):
                cursor = dbapi_connection.cursor()
                cursor.execute("PRAGMA foreign_keys=ON")
                cursor.close()
        else:
            self._engine = create_engine(self.db_url, echo=self.echo)
        
        logger.info(f"Database engine initialized: {self.db_url}")
        return self._engine
    
    def get_engine(self):
        """Get or initialize the engine"""
        if self._engine is None:
            self.init_engine()
        return self._engine
    
    def init_session_maker(self):
        """Initialize the session factory"""
        if self._session_maker is not None:
            return self._session_maker
        
        engine = self.get_engine()
        self._session_maker = sessionmaker(bind=engine, expire_on_commit=False)
        return self._session_maker
    
    def get_session_maker(self):
        """Get or initialize the session maker"""
        if self._session_maker is None:
            self.init_session_maker()
        return self._session_maker
    
    @contextmanager
    def session_scope(self):
        """
        Provide a transactional scope for database operations
        
        Usage:
            with db_manager.session_scope() as session:
                session.add(new_object)
                session.commit()
        """
        SessionLocal = self.get_session_maker()
        session = SessionLocal()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"Session error: {e}")
            raise
        finally:
            session.close()
    
    def create_all_tables(self):
        """Create all tables based on models"""
        engine = self.get_engine()
        try:
            BaseModel.metadata.create_all(engine)
            logger.info("All tables created successfully")
        except Exception as e:
            logger.error(f"Error creating tables: {e}")
            raise
    
    def drop_all_tables(self):
        """Drop all tables (use with caution!)"""
        engine = self.get_engine()
        try:
            BaseModel.metadata.drop_all(engine)
            logger.info("All tables dropped successfully")
        except Exception as e:
            logger.error(f"Error dropping tables: {e}")
            raise
    
    def execute_query(self, query: str):
        """Execute a raw SQL query"""
        engine = self.get_engine()
        with engine.connect() as conn:
            result = conn.execute(text(query))
            conn.commit()
            return result
    
    def get_table_count(self, table_name: str) -> int:
        """Get row count for a table"""
        SessionLocal = self.get_session_maker()
        session = SessionLocal()
        try:
            result = session.execute(text(f"SELECT COUNT(*) FROM {table_name}"))
            count = result.scalar()
            return count or 0
        finally:
            session.close()
    
    def close(self):
        """Close all connections"""
        if self._engine:
            self._engine.dispose()
            logger.info("Database connections closed")


# Global instance
_db_manager = None


def init_database(db_url: str = 'sqlite:///./aetius.db', echo: bool = False) -> DatabaseManager:
    """
    Initialize the global database manager
    
    Args:
        db_url: Database URL
        echo: If True, log SQL statements
    
    Returns:
        DatabaseManager instance
    """
    global _db_manager
    _db_manager = DatabaseManager(db_url=db_url, echo=echo)
    _db_manager.create_all_tables()
    return _db_manager


def get_session() -> Session:
    """Get a new database session"""
    if _db_manager is None:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    SessionLocal = _db_manager.get_session_maker()
    return SessionLocal()


def get_db_manager() -> DatabaseManager:
    """Get the global database manager"""
    if _db_manager is None:
        raise RuntimeError("Database not initialized. Call init_database() first.")
    return _db_manager
