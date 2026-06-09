"""
Aetius - Financial Analysis and Portfolio Management Application
Python3 implementation with SQLite backend
"""

__version__ = "3.0.0"
__author__ = "mente371"

from .database import init_database, get_session, DatabaseManager

__all__ = [
    'init_database',
    'get_session',
    'DatabaseManager',
]