# services.py
"""
Capa de servicios: lógica de negocio del sistema de Inventario.
Valida datos, evita duplicados y controla el flujo entre UI y db.py.
"""

import db


# ----------------------------------------------------
# VALIDACIONES
# ----------------------------------------------------

def validar_texto(campo: str) -> bool:
    return isinstance(campo, str) and campo.strip() != ""


def validar_precio(precio) -> bool:
    try:
        return float(precio) >= 0
    except:
        return False


def validar_cantidad(cantidad) -> bool:
    """Valida que la cantidad sea un entero no negativo."""
    try:
        return int(cantidad) >= 0
    except:
        return False


# ----------------------------------------------------
# SERVICIOS DE NEGOCIO
# ----------------------------------------------------

def agregar_producto(nombre: str, descripcion: str, cantidad, precio, categoria: str):
    """
    Valida datos y agrega un producto nuevo.
    Evita duplicados usando búsqueda por nombre.
    """

    if not validar_texto(nombre):
        return False, "El nombre no puede estar vacío."

    if not validar_precio(precio):
        return False, "El precio debe ser un número positivo."

    if not validar_cantidad(cantidad):
        return False, "La cantidad debe ser un número entero positivo."

    # Validación de duplicado
    existente = db.obtener_por_nombre(nombre)
    if existente:
        return False, f"El producto '{nombre}' ya existe (ID {existente[0]}). Use 'Actualizar producto'."

    # Registrar producto
    db.insertar_producto(
        nombre.strip().capitalize(),
        descripcion.strip() if descripcion else "",
        int(cantidad),
        float(precio),
        categoria.strip().capitalize() if categoria else ""
    )

    return True, "Producto registrado con éxito."


def listar_productos():
    """Retorna una lista de diccionarios para mostrar en UI."""
    filas = db.obtener_todos()
    productos = []

    for f in filas:
        productos.append({
            "id": f[0],
            "nombre": f[1],
            "descripcion": f[2],
            "cantidad": f[3],
            "precio": f[4],
            "categoria": f[5],
            "fecha_hora": f[6]
        })

    return productos


def buscar_producto(prod_id: int):
    """Retorna un producto por ID o None si no existe."""
    fila = db.obtener_por_id(prod_id)

    if not fila:
        return None

    return {
        "id": fila[0],
        "nombre": fila[1],
        "descripcion": fila[2],
        "cantidad": fila[3],
        "precio": fila[4],
        "categoria": fila[5],
        "fecha_hora": fila[6]
    }


def buscar_por_nombre(nombre: str):
    """Busca productos que contengan el texto en su nombre."""
    filas = db.buscar_por_nombre_parcial(nombre)
    productos = []
    
    for f in filas:
        productos.append({
            "id": f[0],
            "nombre": f[1],
            "descripcion": f[2],
            "cantidad": f[3],
            "precio": f[4],
            "categoria": f[5],
            "fecha_hora": f[6]
        })
    
    return productos


def buscar_por_categoria(categoria: str):
    """Busca productos por categoría."""
    filas = db.buscar_por_categoria(categoria)
    productos = []
    
    for f in filas:
        productos.append({
            "id": f[0],
            "nombre": f[1],
            "descripcion": f[2],
            "cantidad": f[3],
            "precio": f[4],
            "categoria": f[5],
            "fecha_hora": f[6]
        })
    
    return productos


def actualizar_producto(prod_id: int, nombre: str, descripcion: str, cantidad, precio, categoria: str):
    """
    Actualiza todos los campos del producto.
    """

    if not validar_texto(nombre):
        return False, "Nombre inválido."

    if not validar_precio(precio):
        return False, "Precio inválido."

    if not validar_cantidad(cantidad):
        return False, "Cantidad inválida."

    filas = db.actualizar_producto(
        prod_id,
        nombre.strip().capitalize(),
        descripcion.strip() if descripcion else "",
        int(cantidad),
        float(precio),
        categoria.strip().capitalize() if categoria else ""
    )

    if filas == 0:
        return False, "No existe un producto con ese ID."

    return True, "Producto actualizado exitosamente."


def borrar_producto(prod_id: int):
    """Elimina un producto por ID."""
    filas = db.eliminar_producto(prod_id)

    if filas == 0:
        return False, "No existe un producto con ese ID."

    return True, "Producto eliminado."


def reporte_bajo_stock(limite: int):
    """
    Retorna productos con cantidad <= límite.
    """

    if not validar_cantidad(limite):
        return None

    todos = listar_productos()

    return [p for p in todos if p["cantidad"] <= limite]
