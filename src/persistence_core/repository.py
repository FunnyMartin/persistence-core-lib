#src/persistence_core/repository.py

from abc import ABC, abstractmethod


class Repository(ABC):
    """Base repository abstraction."""

    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def rollback(self):
        pass

    @abstractmethod
    def close(self):
        pass
