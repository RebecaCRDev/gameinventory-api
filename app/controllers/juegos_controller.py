from fastapi import APIRouter
from app.schemas.juegos_schema import JuegoCreate, JuegoUpdate, JuegoOut
from app.services import juegos_service

router = APIRouter(prefix="/api/juegos", tags=["juegos"])


@router.get("", response_model=list[JuegoOut])
def listar(activos: bool = True, inactivos: bool = False):
    return juegos_service.listar(activos=activos, inactivos=inactivos)


@router.get("/{juego_id}", response_model=JuegoOut)
def detalle(juego_id: int):
    return juegos_service.detalle(juego_id)


@router.post("", response_model=JuegoOut, status_code=201)
def crear(payload: JuegoCreate):
    return juegos_service.crear(payload.model_dump())


@router.put("/{juego_id}", response_model=JuegoOut)
def actualizar(juego_id: int, payload: JuegoUpdate):
    return juegos_service.actualizar(juego_id, payload.model_dump())


@router.delete("/{juego_id}", status_code=204)
def borrar(juego_id: int):
    juegos_service.borrar(juego_id)
    return


@router.patch("/{juego_id}/toggle")
def toggle(juego_id: int):
    return juegos_service.toggle(juego_id)