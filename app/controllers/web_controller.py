from fastapi import APIRouter, Request, Form, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from typing import Optional

from app.services import juegos_service

BASE_DIR = Path(__file__).resolve().parent.parent.parent  # root del proyecto
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

router = APIRouter(tags=["web"])


@router.get("/", response_class=HTMLResponse)
def get_index(request: Request):
    juegos = juegos_service.listar(activos=True, inactivos=False)
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "juegos": juegos, "vista": "activos"}
    )


@router.get("/juegos/inactivos", response_class=HTMLResponse)
def get_inactivos(request: Request):
    juegos = juegos_service.listar(activos=True, inactivos=True)
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "juegos": juegos, "vista": "inactivos"}
    )


@router.get("/juegos/todos", response_class=HTMLResponse)
def get_todos(request: Request):
    juegos = juegos_service.listar(activos=False, inactivos=False)
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "juegos": juegos, "vista": "todos"}
    )


@router.get("/juegos/nuevo", response_class=HTMLResponse)
def get_juego_nuevo(request: Request):
    return templates.TemplateResponse(
        "juego_form.jinja",
        {"request": request, "modo": "nuevo", "juego": None, "error": None}
    )


@router.post("/juegos/nuevo", response_class=HTMLResponse)
def post_juego_nuevo(
    request: Request,
    codigo: Optional[str] = Form(None),
    titulo: str = Form(...),
    plataforma: str = Form(...),
    genero: Optional[str] = Form(None),
    precio: float = Form(0.0),
    stock: int = Form(0),
    estado: int = Form(1),
):
    data = {
        "codigo": codigo,
        "titulo": titulo,
        "plataforma": plataforma,
        "genero": genero,
        "precio": precio,
        "stock": stock,
        "estado": estado,
    }

    try:
        juegos_service.crear(data)
        return RedirectResponse(url="/", status_code=303)
    except HTTPException as e:
        return templates.TemplateResponse(
            "juego_form.jinja",
            {"request": request, "modo": "nuevo", "juego": data, "error": e.detail},
            status_code=e.status_code
        )


@router.get("/juegos/editar/{juego_id}", response_class=HTMLResponse)
def get_juego_editar(request: Request, juego_id: int):
    juego = juegos_service.detalle(juego_id)
    return templates.TemplateResponse(
        "juego_form.jinja",
        {"request": request, "modo": "editar", "juego": juego, "error": None}
    )


@router.post("/juegos/editar/{juego_id}", response_class=HTMLResponse)
def post_juego_editar(
    request: Request,
    juego_id: int,
    codigo: Optional[str] = Form(None),
    titulo: str = Form(...),
    plataforma: str = Form(...),
    genero: Optional[str] = Form(None),
    precio: float = Form(0.0),
    stock: int = Form(0),
    estado: int = Form(1),
):
    data = {
        "codigo": codigo,
        "titulo": titulo,
        "plataforma": plataforma,
        "genero": genero,
        "precio": precio,
        "stock": stock,
        "estado": estado,
    }

    try:
        juegos_service.actualizar(juego_id, data)
        return RedirectResponse(url="/", status_code=303)
    except HTTPException as e:
        return templates.TemplateResponse(
            "juego_form.jinja",
            {"request": request, "modo": "editar", "juego": {"id": juego_id, **data}, "error": e.detail},
            status_code=e.status_code
        )


@router.patch("/juegos/{juego_id}/toggle")
def toggle_estado_web(juego_id: int):
    try:
        return juegos_service.toggle(juego_id)
    except HTTPException as e:
        return JSONResponse({"ok": False, "error": e.detail}, status_code=e.status_code)