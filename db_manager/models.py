from __future__ import annotations

import uuid
from datetime import datetime, date
from typing import Optional

from sqlalchemy import (
    Column, String, Date, DateTime, JSON, text, Index
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import declarative_base


Base = declarative_base()


class Simulation(Base):
    __tablename__ = "simulations"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(200), nullable=False)

    # Request-provided logical window
    requested_start = Column(Date, nullable=False)
    requested_end = Column(Date, nullable=False)

    # Real wall-clock time when request arrived (server time)
    requested_at_real = Column(DateTime(timezone=True), nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    # Optional metadata
    tags = Column(JSON, nullable=True)
    config = Column(JSON, nullable=True)

    created_at = Column(DateTime(timezone=True), nullable=False, server_default=text("CURRENT_TIMESTAMP"))
    updated_at = Column(DateTime(timezone=True), nullable=False, server_default=text("CURRENT_TIMESTAMP"))

    __table_args__ = (
        Index(
            "ix_sim_req_window_real",
            "requested_start", "requested_end", "requested_at_real"
        ),
    )

