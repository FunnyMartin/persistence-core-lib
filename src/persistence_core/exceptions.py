#src/persistence_core/exceptions.py

class PersistenceError(Exception):
    """Base persistence exception."""
    pass


class ConnectionError(PersistenceError):
    """Database connection failed."""
    pass
