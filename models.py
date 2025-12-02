# models.py
from dataclasses import dataclass
from datetime import datetime

@dataclass(frozen=True)
class Producto:
    nombre: str
    precio: float
    fecha_hora: datetime

def crear_producto(nombre: str, precio: float, ts: datetime | None = None) -> Producto:
    ts = ts or datetime.now()
    return Producto(
        nombre=nombre.strip().capitalize(),
        precio=float(precio),
        fecha_hora=ts
    )

def formatear_producto(p: Producto) -> str:
    return f"{p.nombre} - ${p.precio:.2f} - {p.fecha_hora.strftime('%d/%m/%Y %H:%M:%S')}"

