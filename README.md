# Sistema de Gestión de Inventario - Trabajo Final

Este es mi proyecto final del curso de Iniciación con Python del programa Talento Tech. Desarrollé un sistema completo para gestionar inventarios usando Python y SQLite.

## Descripción del Proyecto

El sistema permite administrar productos de un inventario de forma sencilla a través de la terminal. Implementé una arquitectura de tres capas (presentación, lógica y persistencia) para mantener el código organizado y fácil de mantener.

## Funcionalidades Implementadas

El sistema cumple con todos los requisitos solicitados:

- **Registrar productos nuevos**: Se pueden agregar productos con nombre, descripción, cantidad, precio y categoría
- **Visualizar productos**: Lista completa de todos los productos registrados en el inventario
- **Actualizar productos**: Modificación de datos de productos existentes mediante su ID
- **Eliminar productos**: Eliminación de productos del inventario mediante su ID
- **Buscar productos**: Búsqueda por ID (obligatorio) y también implementé búsqueda por nombre y categoría (opcional)
- **Reporte de stock bajo**: Muestra productos con cantidad igual o menor a un límite definido por el usuario

## Estructura de la Base de Datos

La tabla `productos` contiene los siguientes campos:

- **id**: Identificador único (clave primaria, autoincremental)
- **nombre**: Nombre del producto (texto, no nulo)
- **descripcion**: Descripción del producto (texto)
- **cantidad**: Stock disponible (entero, no nulo)
- **precio**: Precio del producto (real, no nulo)
- **categoria**: Categoría del producto (texto)
- **fecha_hora**: Fecha y hora de registro (texto)

## Interfaz de Usuario

Desarrollé una interfaz de terminal con un menú principal que permite acceder a todas las funcionalidades de manera intuitiva. El menú incluye:

1. Agregar Producto
2. Listar Productos
3. Buscar Productos
4. Actualizar Producto
5. Eliminar Producto
6. Reporte de Stock Bajo
7. Salir

## Arquitectura del Sistema

Organicé el código en tres capas bien diferenciadas:

- **Capa de Presentación** (`interfaz.py`): Maneja toda la interacción con el usuario
- **Capa de Lógica** (`logica.py`): Contiene las reglas de negocio y validaciones
- **Capa de Persistencia** (`db.py`): Gestiona la conexión y operaciones con SQLite

## Estructura de Archivos

```
Proyecto Final - Inventario/
│
├── db.py           # Capa de persistencia
├── logica.py       # Capa de lógica de negocio
├── interfaz.py     # Capa de presentación
├── main.py         # Punto de entrada
├── README.md       # Este archivo
├── requirements.txt
└── .gitignore
```

## Instalación y Uso

1. Clonar el repositorio:
```bash
git clone https://github.com/DHerrera85/inventario-talentotech-python-2025.git
cd inventario-talentotech-python-2025
```

2. Ejecutar el programa:
```bash
python main.py
```

## Características Adicionales

- **Sistema de migración automática**: Si se detecta una versión anterior de la base de datos, se actualiza automáticamente sin perder datos
- **Código bien documentado**: Incluí comentarios explicativos en las partes clave del código
- **Código modular**: Utilicé funciones para separar la lógica y facilitar el mantenimiento
- **Validaciones**: Implementé validaciones para evitar errores de entrada de datos


## Autor

**Daniel Herrera**

Proyecto desarrollado como trabajo final del curso de Iniciación con Python - Talento Tech 2025

## Agradecimientos

Un saludo especial al Profe @AgusAlamino por tu dedicación y enseñanza durante todo el curso. Gracias por compartir tus conocimientos y hacer que aprender Python sea una experiencia tan enriquecedora.

## Enlaces

- [Repositorio en GitHub](https://github.com/DHerrera85/inventario-talentotech-python-2025)

