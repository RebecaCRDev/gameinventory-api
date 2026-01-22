import mysql.connector
from fastapi import HTTPException
from app.repositories import juegos_repo


def listar(activos: bool = True, inactivos: bool = False):
    if inactivos:
        return juegos_repo.fetch_inactivos()
    return juegos_repo.fetch_all(only_activos=activos)


def detalle(juego_id: int):
    juego = juegos_repo.fetch_by_id(juego_id)
    if not juego:
        raise HTTPException(status_code=404, detail="Juego no encontrado")
    return juego


def crear(data: dict):
    _normalizar(data)
    _validar_obligatorios(data)

    try:
        new_id = juegos_repo.insert(data)
    except mysql.connector.Error as e:
        if juegos_repo.is_duplicate_codigo_error(e):
            raise HTTPException(status_code=409, detail="Ese código (SKU) ya existe")
        raise HTTPException(status_code=400, detail=f"Error BD: {e}")

    return detalle(new_id)


def actualizar(juego_id: int, data: dict):
    detalle(juego_id)  # valida que existe
    _normalizar(data)
    _validar_obligatorios(data)

    try:
        juegos_repo.update(juego_id, data)
    except mysql.connector.Error as e:
        if juegos_repo.is_duplicate_codigo_error(e):
            raise HTTPException(status_code=409, detail="Ese código (SKU) ya existe")
        raise HTTPException(status_code=400, detail=f"Error BD: {e}")

    return detalle(juego_id)


def borrar(juego_id: int):
    detalle(juego_id)  # valida que existe
    juegos_repo.hard_delete(juego_id)


def toggle(juego_id: int):
    try:
        nuevo = juegos_repo.toggle_estado(juego_id)
    except KeyError:
        raise HTTPException(status_code=404, detail="Juego no encontrado")
    return {"ok": True, "estado": nuevo}


def _normalizar(data: dict):
    if data.get("codigo") is not None:
        data["codigo"] = data["codigo"].strip() or None
    if data.get("genero") is not None:
        data["genero"] = data["genero"].strip() or None
    if "titulo" in data and data["titulo"] is not None:
        data["titulo"] = data["titulo"].strip()
    if "plataforma" in data and data["plataforma"] is not None:
        data["plataforma"] = data["plataforma"].strip()


def _validar_obligatorios(data: dict):
    if not data.get("titulo") or not data.get("plataforma"):
        raise HTTPException(status_code=400, detail="Título y plataforma son obligatorios")