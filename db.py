"""
Capa de persistencia: gestión de la base de datos SQLite.
Maneja la conexión, creación de tablas y operaciones CRUD.
"""

import sqlite3
from datetime import datetime

DB_NAME = "inventario.db"


def conectar():
    """Establece conexión con la base de datos."""
    return sqlite3.connect(DB_NAME)


def verificar_y_migrar_tabla():
    """
    Verifica si la tabla necesita migración y la actualiza si es necesario.
    Convierte la estructura antigua a la nueva con descripcion y categoria.
    """
    conn = conectar()
    cursor = conn.cursor()
    
    # Verificar si la tabla existe
    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type='table' AND name='productos'
    """)
    
    tabla_existe = cursor.fetchone()
    
    if tabla_existe:
        # Verificar columnas existentes
        cursor.execute("PRAGMA table_info(productos)")
        columnas = [col[1] for col in cursor.fetchall()]
        
        # Si no tiene 'descripcion' o 'categoria', necesita migración
        if 'descripcion' not in columnas or 'categoria' not in columnas:
            print("Migrando base de datos a nueva estructura...")
            
            # Crear tabla temporal con nueva estructura
            cursor.execute("""
                CREATE TABLE productos_new (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nombre TEXT NOT NULL,
                    descripcion TEXT,
                    cantidad INTEGER NOT NULL,
                    precio REAL NOT NULL,
                    categoria TEXT,
                    fecha_hora TEXT NOT NULL
                )
            """)
            
            # Copiar datos existentes (agregando valores por defecto para nuevos campos)
            cursor.execute("""
                INSERT INTO productos_new (id, nombre, descripcion, cantidad, precio, categoria, fecha_hora)
                SELECT id, nombre, '', 
                       CASE WHEN LENGTH(nombre) >= 6 THEN CAST(SUBSTR(nombre, 6) AS INTEGER) ELSE stock END,
                       precio, 'General', fecha_hora
                FROM productos
            """)
            
            # Eliminar tabla antigua
            cursor.execute("DROP TABLE productos")
            
            # Renombrar tabla nueva
            cursor.execute("ALTER TABLE productos_new RENAME TO productos")
            
            print("Migración completada.")
    
    conn.commit()
    conn.close()


def crear_tabla():
    """
    Crea la tabla 'productos' si no existe.
    Incluye: id, nombre, descripcion, cantidad, precio, categoria, fecha_hora
    """
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT,
            fecha_hora TEXT NOT NULL
        )
    """)
    
    conn.commit()
    conn.close()


def insertar_producto(nombre: str, descripcion: str, cantidad: int, precio: float, categoria: str):
    """Inserta un nuevo producto en la base de datos."""
    conn = conectar()
    cursor = conn.cursor()
    
    fecha_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria, fecha_hora)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria, fecha_hora))
    
    conn.commit()
    conn.close()


def obtener_todos():
    """Retorna todos los productos ordenados por ID."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM productos ORDER BY id")
    filas = cursor.fetchall()
    
    conn.close()
    return filas


def obtener_por_id(prod_id: int):
    """Retorna un producto específico por su ID."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM productos WHERE id = ?", (prod_id,))
    fila = cursor.fetchone()
    
    conn.close()
    return fila


def obtener_por_nombre(nombre: str):
    """Busca productos por nombre (coincidencia exacta)."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM productos WHERE LOWER(nombre) = LOWER(?)", (nombre,))
    fila = cursor.fetchone()
    
    conn.close()
    return fila


def buscar_por_nombre_parcial(nombre: str):
    """Busca productos que contengan el texto en su nombre."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM productos WHERE LOWER(nombre) LIKE LOWER(?)", (f"%{nombre}%",))
    filas = cursor.fetchall()
    
    conn.close()
    return filas


def buscar_por_categoria(categoria: str):
    """Busca productos por categoría."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM productos WHERE LOWER(categoria) LIKE LOWER(?)", (f"%{categoria}%",))
    filas = cursor.fetchall()
    
    conn.close()
    return filas


def actualizar_producto(prod_id: int, nombre: str, descripcion: str, cantidad: int, precio: float, categoria: str):
    """Actualiza todos los campos de un producto."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("""
        UPDATE productos 
        SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ?
        WHERE id = ?
    """, (nombre, descripcion, cantidad, precio, categoria, prod_id))
    
    filas_afectadas = cursor.rowcount
    conn.commit()
    conn.close()
    
    return filas_afectadas


def eliminar_producto(prod_id: int):
    """Elimina un producto por su ID."""
    conn = conectar()
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM productos WHERE id = ?", (prod_id,))
    
    filas_afectadas = cursor.rowcount
    conn.commit()
    conn.close()
    
    return filas_afectadas


# Inicializar la base de datos al importar el módulo
verificar_y_migrar_tabla()
crear_tabla()
