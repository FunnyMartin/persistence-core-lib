# persistence-core-lib

**Author:** Martin Šilar  
**School:** SPŠE Ječná  
**Type:** Reusable persistence library  
**Language:** Python  

---

## Overview

`persistence-core-lib` is a **generic persistence infrastructure library** designed for reuse across multiple projects.

The library provides:

- database configuration loading
- database connection management
- unified persistence exceptions
- abstract repository interface

The library is intentionally **domain-agnostic**:

- no business logic
- no SQL queries
- no domain entities

Its purpose is to act as a **foundation layer** for applications that need structured, reusable persistence code.

---

## Code Reuse Origin

This library is a **generalized reuse** of persistence-related code originally implemented in the following project:

- Original repository:  
  [library (original source)](https://github.com/FunnyMartin/library)

### Reused source files

The following files served as the base for this library:

- Database configuration:  
  [config.py (original source)](https://github.com/FunnyMartin/library/blob/main/src/db/config.py)

- Database connection handling:  
  [connection.py (original source)](https://github.com/FunnyMartin/library/blob/main/src/db/connection.py)

### Refactoring performed

The original code was:

- extracted from a concrete application
- generalized for reuse across projects
- adapted to environment-based configuration
- extended with explicit exception handling
- wrapped behind clean interfaces

This provides **traceable and verifiable reuse**, satisfying the assignment requirement.

---

## Project Structure

``` text
persistence-core-lib/
├── README.md
└── src/
    └── persistence_core/
        ├── __init__.py
        ├── config.py
        ├── connection.py
        ├── exceptions.py
        └── repository.py
```

---

## Configuration

Database configuration is loaded from environment variables.

### config.py

```python
import os

def load_database_config():
    return {
        "host": os.getenv("DB_HOST", "localhost"),
        "port": int(os.getenv("DB_PORT", 3306)),
        "database": os.getenv("DB_NAME"),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
    }
```

### Required environment variables

``` text
DB_HOST
DB_PORT
DB_NAME
DB_USER
DB_PASSWORD
```

---

## Database Connection

### connection.py

```python
import mysql.connector
from mysql.connector import Error

from .config import load_database_config
from .exceptions import ConnectionError

def get_connection():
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
```

---

## Repository Interface

### repository.py

```python
from abc import ABC, abstractmethod

class Repository(ABC):
    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def rollback(self):
        pass

    @abstractmethod
    def close(self):
        pass
```

Concrete repositories are implemented in consuming projects.

---

## How to Use

### 1. Install / include the library

Clone the repository and include it as a dependency:

```bash
git clone https://github.com/FunnyMartin/persistence-core-lib.git
```

Add it to your project (e.g. via editable install or PYTHONPATH).

---

### 2. Set environment variables

Example (Linux / macOS):

```bash
export DB_HOST=localhost
export DB_PORT=3306
export DB_NAME=bank
export DB_USER=root
export DB_PASSWORD=student
```

---

### 3. Obtain a database connection

```python
from persistence_core.connection import get_connection

conn = get_connection()
```

---

### 4. Implement a concrete repository

```python
from persistence_core.repository import Repository

class AccountRepository(Repository):
    def __init__(self, connection):
        self.conn = connection
        self.cursor = connection.cursor()

    def commit(self):
        self.conn.commit()

    def rollback(self):
        self.conn.rollback()

    def close(self):
        self.cursor.close()
        self.conn.close()
```

---

### 5. Use the repository in your application

```python
conn = get_connection()
repo = AccountRepository(conn)

try:
    # domain logic here
    repo.commit()
except Exception:
    repo.rollback()
    raise
finally:
    repo.close()
```

---

## Design Goals

- explicit separation of persistence concerns
- reusable across unrelated projects
- minimal surface area
- predictable error handling
- easy extension via composition

---

## Intended Usage

This library is intended to be reused by:

- backend services
- CLI tools
- network servers
- educational projects

It is **not** tied to any specific application or domain.

---

## License

MIT License © 2026 Martin Šilar
