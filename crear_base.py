# crear_base.py
"""
Crea la base de datos 'inventario.db' y la tabla 'productos'
según la consigna oficial del Trabajo Final Integrador.
Este archivo se ejecuta SOLO UNA VEZ.
"""

import sqlite3
from colorama import init, Fore

init(autoreset=True)

def crear_tabla_productos():
    conn = sqlite3.connect("inventario.db")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL CHECK(cantidad >= 0),
            precio REAL NOT NULL CHECK(precio >= 0),
            categoria TEXT
        )
    """)

    conn.commit()
    conn.close()
    print(Fore.GREEN + "Base de datos y tabla 'productos' creadas con éxito.")

if __name__ == "__main__":
    crear_tabla_productos()
