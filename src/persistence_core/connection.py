#src/persistence_core/connection.py

import mysql.connector
from mysql.connector import Error

from .config import load_database_config
from .exceptions import ConnectionError


def get_connection():
    """Create and return a database connection."""
    cfg = load_database_config()

    try:
        return mysql.connector.connect(
            host=cfg["host"],
            port=cfg["port"],
            database=cfg["database"],
            user=cfg["user"],
            password=cfg["password"],
            autocommit=False,
        )
    except Error as e:
        raise ConnectionError(str(e)) from e
