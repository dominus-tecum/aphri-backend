import os
from sqlalchemy import create_engine, TypeDecorator, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from uuid import UUID as PythonUUID, uuid4
from app.config import settings

# ============================================================
# CUSTOM UUID TYPE (STORES UUIDs AS VARCHAR(36))
# ============================================================
class UUIDType(TypeDecorator):
    """Custom UUID type that preserves hyphens. Works on SQLite and PostgreSQL."""
    impl = String(36)
    cache_ok = True

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        if isinstance(value, PythonUUID):
            return str(value)
        if isinstance(value, str):
            try:
                PythonUUID(value)
                return value
            except ValueError:
                return None
        return str(value)

    def process_result_value(self, value, dialect):
        if value is None:
            return None
        return value

# ============================================================
# DATABASE URL + ENGINE
# ============================================================
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL environment variable is not set. "
        "Add it in AletCloud app environment variables."
    )

if DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Force psycopg2 driver to avoid SQLAlchemy 2.1 defaulting to psycopg 3
if DATABASE_URL.startswith("postgresql://") and "+" not in DATABASE_URL.split("://")[0]:
    DATABASE_URL = DATABASE_URL.replace("postgresql://", "postgresql+psycopg2://", 1)

engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=5,
    max_overflow=10,
    connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {},
)

# ============================================================
# SESSION LOCAL
# ============================================================
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# ============================================================
# BASE MODEL
# ============================================================
Base = declarative_base()

# ============================================================
# FASTAPI DEPENDENCY
# ============================================================
def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()