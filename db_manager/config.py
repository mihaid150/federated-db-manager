from __future__ import annotations

import os

def env_str(name: str, default: str | None = None) -> str | None:
    v = os.getenv(name, default)
    return v

DB_DSN = env_str("DB_DSN")  # e.g., postgresql+psycopg2://user:pass@host:5432/db
SERVICE_HOST = env_str("SERVICE_HOST", "0.0.0.0")
SERVICE_PORT = int(env_str("SERVICE_PORT", "8080") or "8080")