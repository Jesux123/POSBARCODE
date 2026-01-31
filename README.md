# Sistema POS (Point of Sale) - Django

Sistema completo de Punto de Venta desarrollado con Django y Bootstrap, que incluye gestión de usuarios con roles, clientes, inventario, productos y ventas con soporte para lector de código de barras.

## Características

### 🔐 Sistema de Usuarios con Roles
- **Desarrollador**: Acceso completo al sistema
- **Administrador**: Gestión completa excepto configuraciones de sistema
- **Gerente**: Acceso a reportes y gestión de inventario
- **Cajero**: Acceso al punto de venta y consultas básicas

### 👥 Gestión de Clientes
- Registro completo de clientes
- Historial de compras
- Búsqueda y filtrado

### 📦 Gestión de Productos
- Catálogo de productos con imágenes
- Códigos de barras únicos
- SKU personalizado
- Categorías de productos
- Control de precios y costos
- Alertas de stock bajo

### 📊 Gestión de Inventario
- Movimientos de entrada y salida
- Ajustes de inventario
- Historial completo de movimientos
- Reportes de stock bajo

### 💰 Sistema de Ventas (POS)
- Interfaz intuitiva de punto de venta
- **Soporte para lector de código de barras**
- Búsqueda rápida de productos
- Múltiples métodos de pago (Efectivo, Tarjeta, Transferencia)
- Cálculo automático de IVA (16%)
- Descuentos
- Impresión de tickets
- Cancelación de ventas con restauración de inventario

### 📈 Dashboard
- Estadísticas de ventas del día y mes
- Ventas recientes
- Productos con stock bajo
- Accesos rápidos

## Requisitos

- Python 3.8 o superior
- Django 4.2 o superior
- Pillow (para manejo de imágenes)
- python-barcode (para generación de códigos de barras)

## Instalación

### 1. Clonar o descargar el proyecto

```bash
cd pos_system
```

### 2. Crear un entorno virtual

```bash
python -m venv venv

# En Windows
venv\Scripts\activate

# En Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar la base de datos

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear un superusuario

```bash
python manage.py createsuperuser
```

Sigue las instrucciones para crear tu usuario administrador.

### 6. Cargar datos de ejemplo (opcional)

Puedes crear datos de ejemplo desde el panel de administración de Django.

### 7. Ejecutar el servidor

```bash
python manage.py runserver
```

El sistema estará disponible en: `http://127.0.0.1:8000/`

## Uso del Sistema

### Acceso Inicial

1. Accede a `http://127.0.0.1:8000/`
2. Inicia sesión con el superusuario creado
3. Ve al panel de administración en `http://127.0.0.1:8000/admin/`
4. Crea usuarios adicionales con sus respectivos roles
5. Crea categorías, productos y clientes

### Uso del Lector de Código de Barras

El sistema está diseñado para trabajar con lectores de código de barras USB que emulan un teclado:

1. Ve al **Punto de Venta** (POS)
2. El cursor estará automáticamente en el campo de código de barras
3. Escanea el código de barras del producto
4. El producto se agregará automáticamente al carrito
5. Ajusta la cantidad si es necesario
6. Selecciona el método de pago
7. Completa la venta

### Flujo de Trabajo Recomendado

1. **Configuración Inicial**:
   - Crear categorías de productos
   - Registrar productos con sus códigos de barras
   - Registrar clientes frecuentes

2. **Operación Diaria**:
   - Iniciar sesión como cajero
   - Acceder al Punto de Venta
   - Procesar ventas usando el lector de código de barras
   - Revisar el dashboard para estadísticas

3. **Gestión de Inventario**:
   - Revisar productos con stock bajo
   - Realizar ajustes de inventario
   - Registrar entradas de mercancía

## Estructura del Proyecto

```
pos_system/
├── pos_system/          # Configuración del proyecto
│   ├── settings.py      # Configuraciones
│   ├── urls.py          # URLs principales
│   └── wsgi.py          # WSGI config
├── users/               # App de usuarios
├── customers/           # App de clientes
├── products/            # App de productos
├── inventory/           # App de inventario
├── sales/               # App de ventas
├── templates/           # Templates HTML
│   ├── base.html        # Template base
│   ├── users/           # Templates de usuarios
│   ├── customers/       # Templates de clientes
│   ├── products/        # Templates de productos
│   ├── inventory/       # Templates de inventario
│   └── sales/           # Templates de ventas
├── static/              # Archivos estáticos
├── media/               # Archivos subidos
├── manage.py            # Script de gestión Django
└── requirements.txt     # Dependencias
```

## Tecnologías Utilizadas

- **Backend**: Django 4.2
- **Frontend**: Bootstrap 5.3
- **Base de Datos**: SQLite (desarrollo) / PostgreSQL (producción recomendada)
- **Iconos**: Bootstrap Icons
- **Manejo de Imágenes**: Pillow
- **Códigos de Barras**: python-barcode

## Configuración de Producción

Para usar en producción, modifica `pos_system/settings.py`:

1. Cambia `DEBUG = False`
2. Configura `ALLOWED_HOSTS` con tu dominio
3. Cambia `SECRET_KEY` por una clave segura
4. Configura una base de datos PostgreSQL o MySQL
5. Configura archivos estáticos con `collectstatic`
6. Usa un servidor WSGI como Gunicorn
7. Configura un servidor web como Nginx

## Soporte para Código de Barras

El sistema soporta los siguientes formatos de código de barras:
- EAN-13
- EAN-8
- UPC-A
- Code 39
- Code 128

Los lectores de código de barras USB que emulan teclado funcionarán automáticamente sin configuración adicional.

## Seguridad

- Autenticación requerida para todas las vistas
- Sistema de roles para control de acceso
- Protección CSRF habilitada
- Validación de datos en formularios
- Soft delete para mantener integridad de datos

## Contribuciones

Este es un proyecto de código abierto. Las contribuciones son bienvenidas.

## Licencia

Este proyecto está bajo la Licencia MIT.

## Soporte

Para reportar problemas o solicitar características, por favor crea un issue en el repositorio del proyecto.

## Autor

Sistema POS desarrollado con Django y Bootstrap.

---

**Versión**: 1.0  
**Última actualización**: 2024
