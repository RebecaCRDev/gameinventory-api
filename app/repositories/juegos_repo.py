from typing import Optional, List, Dict, Any
import mysql.connector
from app.database import get_connection

SELECT_FIELDS = "id, codigo, titulo, plataforma, genero, precio, stock, estado"


def fetch_all(only_activos: bool = True) -> List[Dict[str, Any]]:
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    try:
        if only_activos:
            cur.execute(f"""
                SELECT {SELECT_FIELDS}
                FROM juego
                WHERE estado = 1
                ORDER BY id DESC
            """)
        else:
            cur.execute(f"""
                SELECT {SELECT_FIELDS}
                FROM juego
                ORDER BY id DESC
            """)
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()


def fetch_inactivos() -> List[Dict[str, Any]]:
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(f"""
            SELECT {SELECT_FIELDS}
            FROM juego
            WHERE estado = 0
            ORDER BY id DESC
        """)
        return cur.fetchall()
    finally:
        cur.close()
        conn.close()


def fetch_by_id(juego_id: int) -> Optional[Dict[str, Any]]:
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute(f"""
            SELECT {SELECT_FIELDS}
            FROM juego
            WHERE id = %s
        """, (juego_id,))
        return cur.fetchone()
    finally:
        cur.close()
        conn.close()


def insert(data: Dict[str, Any]) -> int:
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            INSERT INTO juego (codigo, titulo, plataforma, genero, precio, stock, estado)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            data.get("codigo"),
            data["titulo"],
            data["plataforma"],
            data.get("genero"),
            data.get("precio", 0.0),
            data.get("stock", 0),
            data.get("estado", 1),
        ))
        conn.commit()
        return cur.lastrowid
    finally:
        cur.close()
        conn.close()


def update(juego_id: int, data: Dict[str, Any]) -> None:
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("""
            UPDATE juego
            SET codigo=%s, titulo=%s, plataforma=%s, genero=%s,
                precio=%s, stock=%s, estado=%s
            WHERE id=%s
        """, (
            data.get("codigo"),
            data["titulo"],
            data["plataforma"],
            data.get("genero"),
            data.get("precio", 0.0),
            data.get("stock", 0),
            data.get("estado", 1),
            juego_id
        ))
        conn.commit()
    finally:
        cur.close()
        conn.close()


def hard_delete(juego_id: int) -> None:
    conn = get_connection()
    cur = conn.cursor()
    try:
        cur.execute("DELETE FROM juego WHERE id = %s", (juego_id,))
        conn.commit()
    finally:
        cur.close()
        conn.close()


def toggle_estado(juego_id: int) -> int:
    conn = get_connection()
    cur = conn.cursor(dictionary=True)
    try:
        cur.execute("SELECT estado FROM juego WHERE id = %s", (juego_id,))
        row = cur.fetchone()
        if not row:
            raise KeyError("not_found")
        nuevo = 0 if int(row["estado"]) == 1 else 1
        cur.execute("UPDATE juego SET estado = %s WHERE id = %s", (nuevo, juego_id))
        conn.commit()
        return nuevo
    finally:
        cur.close()
        conn.close()


def is_duplicate_codigo_error(e: mysql.connector.Error) -> bool:
    msg = str(e)
    return ("Duplicate entry" in msg) and ("codigo" in msg)