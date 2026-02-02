from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from pathlib import Path

from app.controllers.juegos_controller import router as juegos_api_router
from app.controllers.web_controller import router as web_router

BASE_DIR = Path(__file__).resolve().parent.parent

app = FastAPI(title="GameInventory API by REBECA")

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

app.include_router(juegos_api_router)
app.include_router(web_router)
