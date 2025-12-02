"""
Sistema de Gestión de Inventario
Interfaz de usuario por consola con menú interactivo.
"""

import services
from colorama import Fore, Style, init

# Inicializar colorama para Windows
init(autoreset=True)


def limpiar_pantalla():
    """Imprime líneas en blanco para simular limpieza de pantalla."""
    print("\n" * 2)


def mostrar_menu():
    """Muestra el menú principal del sistema."""
    print(Fore.CYAN + "=" * 60)
    print(Fore.CYAN + Style.BRIGHT + "  SISTEMA DE GESTIÓN DE INVENTARIO")
    print(Fore.CYAN + "=" * 60)
    print(Fore.YELLOW + "\n[1] " + Fore.WHITE + "Registrar nuevo producto")
    print(Fore.YELLOW + "[2] " + Fore.WHITE + "Visualizar todos los productos")
    print(Fore.YELLOW + "[3] " + Fore.WHITE + "Actualizar producto por ID")
    print(Fore.YELLOW + "[4] " + Fore.WHITE + "Eliminar producto por ID")
    print(Fore.YELLOW + "[5] " + Fore.WHITE + "Buscar producto por ID")
    print(Fore.YELLOW + "[6] " + Fore.WHITE + "Buscar productos por nombre")
    print(Fore.YELLOW + "[7] " + Fore.WHITE + "Buscar productos por categoría")
    print(Fore.YELLOW + "[8] " + Fore.WHITE + "Reporte de bajo stock")
    print(Fore.RED + "[0] " + Fore.WHITE + "Salir")
    print(Fore.CYAN + "=" * 60)


def registrar_producto():
    """Solicita datos y registra un nuevo producto."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- REGISTRAR NUEVO PRODUCTO ---\n")
    
    nombre = input("Nombre del producto: ")
    descripcion = input("Descripción: ")
    cantidad = input("Cantidad disponible: ")
    precio = input("Precio: ")
    categoria = input("Categoría: ")
    
    exito, mensaje = services.agregar_producto(nombre, descripcion, cantidad, precio, categoria)
    
    if exito:
        print(Fore.GREEN + f"\n✓ {mensaje}")
    else:
        print(Fore.RED + f"\n✗ Error: {mensaje}")
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def visualizar_productos():
    """Muestra todos los productos registrados."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- LISTA DE PRODUCTOS ---\n")
    
    productos = services.listar_productos()
    
    if not productos:
        print(Fore.YELLOW + "No hay productos registrados.")
    else:
        for p in productos:
            print(Fore.CYAN + f"ID: {p['id']}")
            print(Fore.WHITE + f"  Nombre: {p['nombre']}")
            print(f"  Descripción: {p['descripcion']}")
            print(f"  Cantidad: {p['cantidad']}")
            print(f"  Precio: ${p['precio']:.2f}")
            print(f"  Categoría: {p['categoria']}")
            print(f"  Registrado: {p['fecha_hora']}")
            print(Fore.CYAN + "-" * 50)
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def actualizar_producto():
    """Actualiza los datos de un producto existente."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- ACTUALIZAR PRODUCTO ---\n")
    
    try:
        prod_id = int(input("Ingrese el ID del producto a actualizar: "))
    except ValueError:
        print(Fore.RED + "\n✗ ID inválido.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    # Buscar producto actual
    producto = services.buscar_producto(prod_id)
    
    if not producto:
        print(Fore.RED + f"\n✗ No existe un producto con ID {prod_id}.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    print(Fore.YELLOW + f"\nProducto actual: {producto['nombre']}")
    print("Ingrese los nuevos datos (deje en blanco para mantener el actual):\n")
    
    nombre = input(f"Nombre [{producto['nombre']}]: ") or producto['nombre']
    descripcion = input(f"Descripción [{producto['descripcion']}]: ") or producto['descripcion']
    cantidad = input(f"Cantidad [{producto['cantidad']}]: ") or str(producto['cantidad'])
    precio = input(f"Precio [{producto['precio']}]: ") or str(producto['precio'])
    categoria = input(f"Categoría [{producto['categoria']}]: ") or producto['categoria']
    
    exito, mensaje = services.actualizar_producto(prod_id, nombre, descripcion, cantidad, precio, categoria)
    
    if exito:
        print(Fore.GREEN + f"\n✓ {mensaje}")
    else:
        print(Fore.RED + f"\n✗ Error: {mensaje}")
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def eliminar_producto():
    """Elimina un producto por su ID."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- ELIMINAR PRODUCTO ---\n")
    
    try:
        prod_id = int(input("Ingrese el ID del producto a eliminar: "))
    except ValueError:
        print(Fore.RED + "\n✗ ID inválido.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    # Buscar producto para confirmar
    producto = services.buscar_producto(prod_id)
    
    if not producto:
        print(Fore.RED + f"\n✗ No existe un producto con ID {prod_id}.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    print(Fore.YELLOW + f"\nProducto a eliminar: {producto['nombre']}")
    confirmacion = input(Fore.RED + "¿Está seguro? (s/n): ").lower()
    
    if confirmacion != 's':
        print(Fore.YELLOW + "\nOperación cancelada.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    exito, mensaje = services.borrar_producto(prod_id)
    
    if exito:
        print(Fore.GREEN + f"\n✓ {mensaje}")
    else:
        print(Fore.RED + f"\n✗ Error: {mensaje}")
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def buscar_por_id():
    """Busca y muestra un producto por su ID."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- BUSCAR PRODUCTO POR ID ---\n")
    
    try:
        prod_id = int(input("Ingrese el ID del producto: "))
    except ValueError:
        print(Fore.RED + "\n✗ ID inválido.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    producto = services.buscar_producto(prod_id)
    
    if not producto:
        print(Fore.RED + f"\n✗ No se encontró un producto con ID {prod_id}.")
    else:
        print(Fore.CYAN + "\n--- RESULTADO ---")
        print(Fore.WHITE + f"ID: {producto['id']}")
        print(f"Nombre: {producto['nombre']}")
        print(f"Descripción: {producto['descripcion']}")
        print(f"Cantidad: {producto['cantidad']}")
        print(f"Precio: ${producto['precio']:.2f}")
        print(f"Categoría: {producto['categoria']}")
        print(f"Registrado: {producto['fecha_hora']}")
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def buscar_por_nombre():
    """Busca productos por nombre (búsqueda parcial)."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- BUSCAR PRODUCTOS POR NOMBRE ---\n")
    
    nombre = input("Ingrese el nombre o parte del nombre: ")
    
    if not nombre.strip():
        print(Fore.RED + "\n✗ Debe ingresar un nombre para buscar.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    productos = services.buscar_por_nombre(nombre)
    
    if not productos:
        print(Fore.YELLOW + f"\nNo se encontraron productos que contengan '{nombre}'.")
    else:
        print(Fore.CYAN + f"\n--- RESULTADOS ({len(productos)} encontrados) ---\n")
        for p in productos:
            print(Fore.CYAN + f"ID: {p['id']}")
            print(Fore.WHITE + f"  Nombre: {p['nombre']}")
            print(f"  Descripción: {p['descripcion']}")
            print(f"  Cantidad: {p['cantidad']}")
            print(f"  Precio: ${p['precio']:.2f}")
            print(f"  Categoría: {p['categoria']}")
            print(Fore.CYAN + "-" * 50)
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def buscar_por_categoria():
    """Busca productos por categoría."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- BUSCAR PRODUCTOS POR CATEGORÍA ---\n")
    
    categoria = input("Ingrese la categoría: ")
    
    if not categoria.strip():
        print(Fore.RED + "\n✗ Debe ingresar una categoría para buscar.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    productos = services.buscar_por_categoria(categoria)
    
    if not productos:
        print(Fore.YELLOW + f"\nNo se encontraron productos en la categoría '{categoria}'.")
    else:
        print(Fore.CYAN + f"\n--- RESULTADOS ({len(productos)} encontrados) ---\n")
        for p in productos:
            print(Fore.CYAN + f"ID: {p['id']}")
            print(Fore.WHITE + f"  Nombre: {p['nombre']}")
            print(f"  Descripción: {p['descripcion']}")
            print(f"  Cantidad: {p['cantidad']}")
            print(f"  Precio: ${p['precio']:.2f}")
            print(f"  Categoría: {p['categoria']}")
            print(Fore.CYAN + "-" * 50)
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def reporte_bajo_stock():
    """Genera reporte de productos con bajo stock."""
    print(Fore.GREEN + Style.BRIGHT + "\n--- REPORTE DE BAJO STOCK ---\n")
    
    try:
        limite = int(input("Ingrese el límite de cantidad: "))
    except ValueError:
        print(Fore.RED + "\n✗ Límite inválido.")
        input(Fore.CYAN + "\nPresione ENTER para continuar...")
        return
    
    productos = services.reporte_bajo_stock(limite)
    
    if productos is None:
        print(Fore.RED + "\n✗ Límite inválido.")
    elif not productos:
        print(Fore.YELLOW + f"\nNo hay productos con cantidad <= {limite}.")
    else:
        print(Fore.RED + f"\n--- PRODUCTOS CON STOCK BAJO (≤ {limite}) ---\n")
        for p in productos:
            print(Fore.CYAN + f"ID: {p['id']}")
            print(Fore.WHITE + f"  Nombre: {p['nombre']}")
            print(Fore.RED + f"  Cantidad: {p['cantidad']} ⚠")
            print(Fore.WHITE + f"  Precio: ${p['precio']:.2f}")
            print(f"  Categoría: {p['categoria']}")
            print(Fore.CYAN + "-" * 50)
    
    input(Fore.CYAN + "\nPresione ENTER para continuar...")


def main():
    """Función principal del programa."""
    
    while True:
        limpiar_pantalla()
        mostrar_menu()
        
        opcion = input(Fore.YELLOW + "\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            visualizar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_por_id()
        elif opcion == "6":
            buscar_por_nombre()
        elif opcion == "7":
            buscar_por_categoria()
        elif opcion == "8":
            reporte_bajo_stock()
        elif opcion == "0":
            print(Fore.GREEN + Style.BRIGHT + "\n¡Gracias por usar el sistema!")
            print(Fore.CYAN + "Hasta pronto.\n")
            break
        else:
            print(Fore.RED + "\n✗ Opción inválida. Intente nuevamente.")
            input(Fore.CYAN + "\nPresione ENTER para continuar...")


if __name__ == "__main__":
    main()
