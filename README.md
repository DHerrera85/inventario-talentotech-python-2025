# 📦 Sistema de Gestión de Inventario

Sistema completo de gestión de inventario desarrollado en Python con SQLite, implementando una arquitectura de tres capas.

## 🚀 Características

- ✅ CRUD completo de productos (Crear, Leer, Actualizar, Eliminar)
- 🔍 Búsqueda por nombre y categoría
- 📊 Gestión de stock con cantidades y precios
- 💾 Base de datos SQLite
- 🏗️ Arquitectura en tres capas (Presentación, Lógica, Persistencia)
- 🔄 Sistema de migración automática de base de datos

## 📋 Requisitos

- Python 3.7 o superior
- SQLite3 (incluido en Python)

## 🛠️ Instalación

1. Clona el repositorio:
```bash
git clone https://github.com/DHerrera85/inventario-talentotech-python-2025.git
cd inventario-talentotech-python-2025
```

2. (Opcional) Crea un entorno virtual:
```bash
python -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. Ejecuta el programa:
```bash
python main.py
```

## 📁 Estructura del Proyecto

```
inventario-talentotech-python-2025/
│
├── db.py           # Capa de persistencia (Base de datos)
├── logica.py       # Capa de lógica de negocio
├── interfaz.py     # Capa de presentación (Interfaz de usuario)
├── main.py         # Punto de entrada de la aplicación
├── README.md       # Documentación
├── requirements.txt # Dependencias
└── .gitignore      # Archivos ignorados por Git
```

## 💡 Uso

El sistema presenta un menú interactivo con las siguientes opciones:

1. **Agregar Producto**: Registra un nuevo producto con nombre, descripción, cantidad, precio y categoría
2. **Listar Productos**: Muestra todos los productos del inventario
3. **Buscar Productos**: Búsqueda por nombre o categoría
4. **Actualizar Producto**: Modifica la información de un producto existente
5. **Eliminar Producto**: Elimina un producto del inventario
6. **Salir**: Cierra la aplicación

## 🏛️ Arquitectura

El proyecto sigue una arquitectura de tres capas:

- **Capa de Presentación** (`interfaz.py`): Maneja la interacción con el usuario
- **Capa de Lógica** (`logica.py`): Contiene las reglas de negocio y validaciones
- **Capa de Persistencia** (`db.py`): Gestiona la base de datos SQLite

## 📊 Base de Datos

La tabla `productos` contiene los siguientes campos:
- `id`: Identificador único (autoincremental)
- `nombre`: Nombre del producto
- `descripcion`: Descripción del producto
- `cantidad`: Stock disponible
- `precio`: Precio del producto
- `categoria`: Categoría del producto
- `fecha_hora`: Fecha y hora de registro

## 🔄 Migración de Base de Datos

El sistema incluye un mecanismo automático de migración que actualiza la estructura de la base de datos si usabas una versión anterior, agregando los campos `descripcion` y `categoria` sin perder datos existentes.

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu funcionalidad (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Agregar nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto es de código abierto y está disponible bajo la Licencia MIT.

## ✨ Autor

**Daniel Herrera**
- GitHub: [@DHerrera85](https://github.com/DHerrera85)

Proyecto desarrollado como parte del programa Talento Tech - Python 2025

## 🔗 Enlaces

- [Repositorio en GitHub](https://github.com/DHerrera85/inventario-talentotech-python-2025)
- [Reportar un problema](https://github.com/DHerrera85/inventario-talentotech-python-2025/issues)
