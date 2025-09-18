from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker

from db_manager.config import DB_DSN

if not DB_DSN:
    raise RuntimeError("DB_DSN env var is not set. Example: postgresql+psycopg2://user:pass@host:5432/db")

engine = create_engine(DB_DSN, pool_pre_ping=True, future=True)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)

def init_db() -> None:
    """Create Timescale extension, if available, and create tables.
    It requires SUPERUSER or appropriate privileges to install extension"""

    from db_manager.models import Base

    with engine.begin() as conn:
        try:
            conn.execute(text("CREATE EXTENSION IF NOT EXISTS timescaledb"))
        except Exception:
            # Extension creation might fail when not allowed — continue with base Postgres
            pass
        Base.metadata.create_all(bind=conn)

@contextmanager
def session_scope() -> Iterator[SessionLocal]:
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
