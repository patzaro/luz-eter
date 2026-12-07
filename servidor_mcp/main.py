"""Servidor MCP que expone un CSV de usuarios como herramientas para asistentes de IA.

Transporte por defecto: stdio.

Ejecutar en local:
    py main.py
"""

from __future__ import annotations

import threading
from pathlib import Path

import pandas as pd
from mcp.server.fastmcp import FastMCP

CSV_PATH = Path(__file__).resolve().parent / "usuarios.csv"
COLUMNAS = ["nombre", "edad", "ciudad"]

mcp = FastMCP(
    "usuarios-csv",
    instructions=(
        "Gestiona un listado de usuarios guardado en usuarios.csv. "
        "Usa buscar_usuario para consultar, listar_usuarios para ver todos "
        "y agregar_usuario para dar de alta uno nuevo."
    ),
)

# Evita escrituras simultáneas sobre el CSV.
_lock = threading.Lock()


def _normalizar(texto: str) -> str:
    """Normaliza espacios y mayúsculas para comparar nombres."""
    return " ".join(str(texto).split()).casefold()


def _leer_usuarios() -> pd.DataFrame:
    """Lee el CSV y devuelve un DataFrame con las columnas esperadas."""
    if not CSV_PATH.exists():
        return pd.DataFrame(columns=COLUMNAS)
    if CSV_PATH.stat().st_size == 0:
        return pd.DataFrame(columns=COLUMNAS)
    df = pd.read_csv(CSV_PATH)
    for columna in COLUMNAS:
        if columna not in df.columns:
            raise ValueError(f"El CSV no tiene la columna obligatoria '{columna}'.")
    return df


def _a_dict(fila: pd.Series) -> dict:
    return {
        "nombre": str(fila["nombre"]),
        "edad": int(fila["edad"]),
        "ciudad": str(fila["ciudad"]),
    }


@mcp.tool()
def buscar_usuario(nombre: str) -> dict:
    """Busca un usuario por su nombre y devuelve su edad y ciudad.

    La búsqueda no distingue mayúsculas ni espacios sobrantes.
    """
    if not nombre.strip():
        raise ValueError("El nombre no puede estar vacío.")

    df = _leer_usuarios()
    if df.empty:
        raise ValueError("Todavía no hay usuarios registrados.")

    objetivo = _normalizar(nombre)
    coincidencias = df[df["nombre"].map(_normalizar) == objetivo]
    if coincidencias.empty:
        raise ValueError(f"No existe ningún usuario llamado '{nombre}'.")
    return _a_dict(coincidencias.iloc[0])


@mcp.tool()
def listar_usuarios() -> list[dict]:
    """Devuelve todos los usuarios registrados en el CSV."""
    df = _leer_usuarios()
    return [_a_dict(fila) for _, fila in df.iterrows()]


@mcp.tool()
def agregar_usuario(nombre: str, edad: int, ciudad: str) -> dict:
    """Añade un usuario nuevo al CSV y devuelve el registro creado.

    El nombre no puede repetirse y la edad debe estar entre 1 y 129 años.
    """
    nombre = " ".join(nombre.split())
    ciudad = " ".join(ciudad.split())
    if not nombre or not ciudad:
        raise ValueError("El nombre y la ciudad no pueden estar vacíos.")
    if not 1 <= edad <= 129:
        raise ValueError("La edad debe estar entre 1 y 129 años.")

    with _lock:
        df = _leer_usuarios()
        if not df.empty and (df["nombre"].map(_normalizar) == _normalizar(nombre)).any():
            raise ValueError(f"Ya existe un usuario llamado '{nombre}'.")

        nuevo = pd.DataFrame([{"nombre": nombre, "edad": edad, "ciudad": ciudad}])
        df = pd.concat([df, nuevo], ignore_index=True)
        df[COLUMNAS].to_csv(CSV_PATH, index=False)

    return {
        "mensaje": f"Usuario '{nombre}' agregado correctamente.",
        "usuario": {"nombre": nombre, "edad": edad, "ciudad": ciudad},
    }


if __name__ == "__main__":
    mcp.run()
