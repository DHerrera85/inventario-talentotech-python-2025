# ui_cli.py
"""
Interfaz de usuario por consola.
Colores, menú y funciones de entrada.
"""

from colorama import Fore, Style

# --- Colores ---
def c_ok(msg: str):
    print(Fore.GREEN + msg + Style.RESET_ALL)

def c_err(msg: str):
    print(Fore.RED + msg + Style.RESET_ALL)

def c_warn(msg: str):
    print(Fore.YELLOW + msg + Style.RESET_ALL)

def c_info(msg: str):
    print(Fore.CYAN + msg + Style.RESET_ALL)

# --- Menú principal ---
def mostrar_menu():
    print("\n--- MENÚ PRINCIPAL ---")
    print("1. Agregar producto")
    print("2. Listar productos")
    print("3. Actualizar stock por ID")
    print("4. Eliminar producto por ID")
    print("5. Salir")


# --- Lectura de datos ---
def pedir_datos_alta():
    nombre = input("Nombre del producto: ").strip()
    precio = input("Precio: ").strip()
    stock = input("Stock inicial: ").strip()
    return nombre, precio, stock


def pedir_id_para_borrar():
    return input("Ingrese el ID del producto a eliminar: ").strip()


def pedir_id_para_actualizar():
    return input("ID del producto a modificar: ").strip()


def pedir_nuevo_stock():
    return input("Nuevo stock: ").strip()
