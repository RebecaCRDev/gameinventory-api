# GameInventory API – Acceso a Datos sin ORM

## Autor

- Nombre y apellidos: REBECA CRISTOBAL
- GitHub: https://github.com/RebecaCRDev

## Descripción

API REST desarrollada en Python con FastAPI para la gestión de una tabla de videojuegos (CRUD).  
El acceso a datos se realiza **sin ORM**, mediante sentencias SQL directas y conexión a **MySQL**.  
El proyecto sigue una **arquitectura por capas** (controller / service / repository) y añade una capa web opcional con Jinja2.

## Tecnologías

- Python
- FastAPI
- MySQL
- mysql-connector-python
- Jinja2

## Estructura del proyecto

app/
controllers/
juegos_controller.py # Endpoints API REST
web_controller.py # Monolito web (HTML)
services/
juegos_service.py # Lógica de negocio
repositories/
juegos_repo.py # Acceso a datos (SQL)
schemas/
juegos_schema.py # Esquemas Pydantic
database.py # Conexión MySQL
main.py # Arranque FastAPI
docs/
init_db.sql # Script SQL de inicialización
templates/
index.html
juego_form.html
static/
style.css

## Base de datos

El script de inicialización se encuentra en:

- `docs/init_db.sql`

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=
DB_NAME=gameinventory
DB_PORT=3306
```

## Instalación y ejecución

Crear y activar entorno virtual.

## Instalar dependencias:

python -m pip install -r requirements.txt

## Ejecutar la aplicación:

python -m uvicorn app.main:app --reload

## Documentación

Swagger: http://127.0.0.1:8000/docs

## Endpoints principales

GET /api/juegos
GET /api/juegos/{id}
POST /api/juegos
PUT /api/juegos/{id}
DELETE /api/juegos/{id}
PATCH /api/juegos/{id}/toggle
