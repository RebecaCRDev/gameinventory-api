from pydantic import BaseModel, Field
from typing import Optional

class JuegoBase(BaseModel):
    codigo: Optional[str] = None
    titulo: str = Field(min_length=1)
    plataforma: str = Field(min_length=1)
    genero: Optional[str] = None
    precio: float = 0.0
    stock: int = 0
    estado: int = 1

class JuegoCreate(JuegoBase):
    pass

class JuegoUpdate(JuegoBase):
    pass

class JuegoOut(JuegoBase):
    id: int