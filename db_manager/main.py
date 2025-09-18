from __future__ import annotations

from datetime import datetime
from typing import List

from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select

from db_manager.db import init_db, session_scope, SessionLocal
from db_manager.models import Simulation
from db_manager.schemas import SimulationCreate, SimulationOut


def get_db():
    db = SessionLocal()
    try:
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()


app = FastAPI(title="Federated Database Manager", version="0.1.0")


@app.on_event("startup")
def _startup():
    init_db()


@app.get("/healthz")
def healthz():
    return {"status": "ok", "ts": datetime.utcnow().isoformat()}


@app.post("/simulations", response_model=SimulationOut)
def create_simulation(payload: SimulationCreate, db: Session = Depends(get_db)):
    # requested_at_real is server-side; DB default handles it, but we also keep updated_at
    sim = Simulation(
        name=payload.name,
        requested_start=payload.requested_start,
        requested_end=payload.requested_end,
        tags=payload.tags,
        config=payload.config,
    )
    db.add(sim)
    db.flush()  # populate PK
    db.refresh(sim)
    return sim


@app.get("/simulations", response_model=List[SimulationOut])
def list_simulations(db: Session = Depends(get_db)):
    rows = db.execute(select(Simulation).order_by(Simulation.created_at.desc()).limit(200)).scalars().all()
    return rows


@app.get("/simulations/{sim_id}", response_model=SimulationOut)
def get_simulation(sim_id: str, db: Session = Depends(get_db)):
    sim = db.get(Simulation, sim_id)
    if not sim:
        raise HTTPException(status_code=404, detail="simulation not found")
    return sim

