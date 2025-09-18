from __future__ import annotations

from datetime import date, datetime
from typing import Any, List, Optional

from pydantic import BaseModel, Field


class SimulationCreate(BaseModel):
    name: str
    requested_start: date
    requested_end: date
    tags: Optional[List[str]] = None
    config: Optional[dict[str, Any]] = None


class SimulationOut(BaseModel):
    id: str
    name: str
    requested_start: date
    requested_end: date
    requested_at_real: datetime
    tags: Optional[list[str]] = None
    config: Optional[dict[str, Any]] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

