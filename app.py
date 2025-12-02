# app.py
from colorama import init
from ui_cli import (
    c_ok, c_warn, c_err, c_info,
    mostrar_menu, pedir_datos_alta,
    pedir_nuevo_stock
)
import services

def menu():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        # -------------------------
        # 1. Agregar producto
        # -------------------------
        if opcion == "1":
            nombre, precio, stock = pedir_datos_alta()
            ok, msg = services.agregar_producto(nombre, precio, stock)
            (c_ok if ok else c_err)(msg)

        # -------------------------
        # 2. Consultar productos
        # -------------------------
        elif opcion == "2":
            productos = services.listar_productos()
            if not productos:
                c_warn("No hay productos cargados.")
            else:
                c_info("\n--- LISTA DE PRODUCTOS ---")
                for p in productos:
                    print(f"ID {p['id']} | {p['nombre']} | ${p['precio']} | Stock: {p['stock']} | {p['fecha_hora']}")

        # -------------------------
        # 3. Actualizar stock
        # -------------------------
        elif opcion == "3":
            prod_id = input("ID del producto a modificar: ").strip()
            if not prod_id.isdigit():
                c_err("El ID debe ser un número.")
                continue

            nuevo_stock = pedir_nuevo_stock()
            ok, msg = services.modificar_stock(int(prod_id), nuevo_stock)
            (c_ok if ok else c_err)(msg)

        # -------------------------
        # 4. Eliminar producto
        # -------------------------
        elif opcion == "4":
            prod_id = input("ID del producto a eliminar: ").strip()
            if not prod_id.isdigit():
                c_err("El ID debe ser un número.")
                continue

            ok, msg = services.borrar_producto(int(prod_id))
            (c_ok if ok else c_err)(msg)

        # -------------------------
        # 5. Salir
        # -------------------------
        elif opcion == "5":
            c_ok("¡Hasta luego!")
            break

        else:
            c_err("Opción inválida.")

if __name__ == "__main__":
    init(autoreset=True)
    menu()
