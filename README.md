# Glow Beauty - Sistema de Gestión de Inventario

Sistema web desarrollado en Django para la gestión de inventario de productos cosméticos y de belleza.

## Características

- **Gestión de productos**: Registro completo con código, nombre, marca, categoría, precios, stock, lote, proveedor y fecha de vencimiento.
- **Control de inventario**: Stock actual, niveles mínimos/máximos y ubicación por producto.
- **Movimientos de stock**: Entradas (Compra, Ajuste positivo) y salidas (Venta, Producto dañado, Vencido, Ajuste negativo).
- **Alertas automáticas**: Notificaciones de stock bajo, productos vencidos y próximos a vencer.
- **Roles de usuario**: Administrador, Bodega y Consulta con permisos diferenciados.
- **Auditoría**: Registro detallado de todas las acciones realizadas en el sistema.
- **API REST**: Endpoints disponibles para integración con otros sistemas.
- **Panel de dashboard**: Visualización de estadísticas y resúmenes.
- **Subida de imágenes**: Soporte para imágenes de productos.

## Requisitos

- Python 3.10+
- MySQL
- Windows (el script de configuración está diseñado para PowerShell)

## Instalación rápida

Ejecutar el script de configuración:

```powershell
.\setup.ps1
```

Este script crea el entorno virtual, instala dependencias, ejecuta migraciones y carga datos iniciales.

## Instalación manual

```powershell
# Crear entorno virtual
python -m venv venv
.\venv\Scripts\Activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar base de datos MySQL
# Crear una base de datos llamada 'glowbeauty_db'

# Ejecutar migraciones
python manage.py migrate

# Cargar datos iniciales
python manage.py load_initial_data

# Iniciar servidor
python manage.py runserver
```

## Usuarios por defecto

| Usuario    | Contraseña | Rol            |
|------------|-----------|----------------|
| admin      | admin     | Administrador  |
| bodega     | bodega    | Bodega         |
| consulta   | consulta  | Consulta       |

## Tecnologías

- **Backend**: Django 4.x, Django REST Framework
- **Base de datos**: MySQL
- **Frontend**: Bootstrap 5, Bootstrap Icons
- **Idioma**: Español (Perú)

## Estructura del proyecto

```
glowbeauty/
├── api/              # API REST
├── categorias/       # Categorías de productos
├── config/           # Configuración de Django
├── dashboard/        # Panel principal
├── inventario/       # Gestión de inventario
├── movimientos/      # Movimientos y alertas
├── productos/        # Catálogo de productos
├── usuarios/         # Usuarios, roles y auditoría
├── templates/        # Plantillas HTML
├── static/           # Archivos estáticos (CSS, JS)
└── media/            # Imágenes subidas
```
