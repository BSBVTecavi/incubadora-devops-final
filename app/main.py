import os
from datetime import datetime, timezone
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field


app = FastAPI(title="Incubadora API", version=os.getenv("APP_VERSION", "1.0.0"))
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_methods=["*"],
    allow_headers=["*"],
)
_items: dict[int, dict[str, Any]] = {}
_next_id = 1


class IncubadoraIn(BaseModel):
    nombre: str = Field(min_length=2, max_length=100)
    temperatura: float = Field(ge=0, le=100)
    alerta: bool = False


class Incubadora(IncubadoraIn):
    id: int
    creado_en: str


@app.get("/", tags=["info"])
def root() -> dict[str, str]:
    return {"servicio": "incubadora-api", "estado": "ok", "docs": "/docs"}


@app.get("/health", tags=["operación"])
def health() -> dict[str, str]:
    database = "no-configurada"
    database_url = os.getenv("DATABASE_URL")
    if database_url:
        try:
            import psycopg2

            with psycopg2.connect(database_url, connect_timeout=3):
                database = "ok"
        except Exception:
            database = "no-disponible"
    return {"estado": "ok", "servicio": "api", "database": database}


@app.get("/version", tags=["info"])
def version() -> dict[str, str]:
    return {"version": app.version, "commit": os.getenv("GIT_COMMIT", "local")}


@app.get("/incubadoras", response_model=list[Incubadora], tags=["incubadoras"])
def listar_incubadoras() -> list[dict[str, Any]]:
    return list(_items.values())


@app.post("/incubadoras", response_model=Incubadora, status_code=201, tags=["incubadoras"])
def crear_incubadora(item: IncubadoraIn) -> dict[str, Any]:
    global _next_id
    record = {"id": _next_id, **item.model_dump(), "creado_en": datetime.now(timezone.utc).isoformat()}
    _items[_next_id] = record
    _next_id += 1
    return record


@app.get("/incubadoras/{item_id}", response_model=Incubadora, tags=["incubadoras"])
def obtener_incubadora(item_id: int) -> dict[str, Any]:
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Incubadora no encontrada")
    return _items[item_id]


@app.delete("/incubadoras/{item_id}", status_code=204, tags=["incubadoras"])
def eliminar_incubadora(item_id: int) -> None:
    if item_id not in _items:
        raise HTTPException(status_code=404, detail="Incubadora no encontrada")
    del _items[item_id]
