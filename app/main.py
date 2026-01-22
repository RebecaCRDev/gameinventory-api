from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.controllers.juegos_controller import router as juegos_api_router
from app.controllers.web_controller import router as web_router

BASE_DIR = Path(__file__).resolve().parent.parent  # raíz del proyecto

app = FastAPI(title="GameInventory API by REBECA")

# Static
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# API REST (JSON)
app.include_router(juegos_api_router)

