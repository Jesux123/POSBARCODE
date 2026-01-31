# Estructura del Proyecto - Sistema POS

## Resumen del Sistema

Sistema completo de Punto de Venta (POS) desarrollado con Django 4.2 y Bootstrap 5, que incluye:

- ✅ Sistema de autenticación con 4 roles de usuario
- ✅ Gestión completa de clientes
- ✅ Catálogo de productos con códigos de barras
- ✅ Control de inventario con historial
- ✅ Punto de venta con soporte para lector de código de barras
- ✅ Dashboard con estadísticas en tiempo real
- ✅ Interfaz responsive con Bootstrap 5

## Estructura de Archivos

```
pos_system/
│
├── manage.py                    # Script principal de Django
├── requirements.txt             # Dependencias del proyecto
├── README.md                    # Documentación principal
├── GUIA_RAPIDA.md              # Guía rápida de uso
├── ESTRUCTURA_PROYECTO.md      # Este archivo
├── setup.sh                     # Script de instalación (Linux/Mac)
├── setup.bat                    # Script de instalación (Windows)
├── .gitignore                   # Archivos ignorados por Git
│
├── pos_system/                  # Configuración principal del proyecto
│   ├── __init__.py
│   ├── settings.py             # Configuraciones de Django
│   ├── urls.py                 # URLs principales
│   ├── wsgi.py                 # Configuración WSGI
│   └── asgi.py                 # Configuración ASGI
│
├── users/                       # App de usuarios y autenticación
│   ├── __init__.py
│   ├── models.py               # Modelo User con roles
│   ├── views.py                # Vistas de login/logout
│   ├── urls.py                 # URLs de usuarios
│   ├── admin.py                # Configuración del admin
│   └── apps.py                 # Configuración de la app
│
├── customers/                   # App de clientes
│   ├── __init__.py
│   ├── models.py               # Modelo Customer
│   ├── views.py                # CRUD de clientes
│   ├── urls.py                 # URLs de clientes
│   ├── admin.py                # Configuración del admin
│   └── apps.py                 # Configuración de la app
│
├── products/                    # App de productos
│   ├── __init__.py
│   ├── models.py               # Modelos Product y Category
│   ├── views.py                # CRUD de productos
│   ├── urls.py                 # URLs de productos
│   ├── admin.py                # Configuración del admin
│   └── apps.py                 # Configuración de la app
│
├── inventory/                   # App de inventario
│   ├── __init__.py
│   ├── models.py               # Modelo InventoryMovement
│   ├── views.py                # Gestión de inventario
│   ├── urls.py                 # URLs de inventario
│   ├── admin.py                # Configuración del admin
│   └── apps.py                 # Configuración de la app
│
├── sales/                       # App de ventas
│   ├── __init__.py
│   ├── models.py               # Modelos Sale y SaleItem
│   ├── views.py                # POS y gestión de ventas
│   ├── urls.py                 # URLs de ventas
│   ├── admin.py                # Configuración del admin
│   └── apps.py                 # Configuración de la app
│
├── templates/                   # Templates HTML
│   ├── base.html               # Template base con Bootstrap
│   ├── users/
│   │   └── login.html          # Página de login
│   └── sales/
│       ├── dashboard.html      # Dashboard principal
│       └── pos.html            # Punto de venta
│
├── static/                      # Archivos estáticos (CSS, JS, imágenes)
├── media/                       # Archivos subidos (imágenes de productos)
└── staticfiles/                 # Archivos estáticos recopilados
```

## Modelos de Base de Datos

### User (users.models.User)
- Extiende AbstractUser de Django
- Campos adicionales:
  - `role`: Rol del usuario (developer, admin, manager, cashier)
  - `phone`: Teléfono
  - `address`: Dirección
- Métodos:
  - `is_developer()`, `is_admin()`, `is_manager()`, `is_cashier()`

### Customer (customers.models.Customer)
- `first_name`, `last_name`: Nombre completo
- `email`, `phone`: Contacto
- `address`, `city`, `state`, `postal_code`: Dirección completa
- `notes`: Notas adicionales
- `is_active`: Estado del cliente

### Category (products.models.Category)
- `name`: Nombre de la categoría
- `description`: Descripción
- `is_active`: Estado

### Product (products.models.Product)
- `name`, `description`: Información del producto
- `barcode`: Código de barras único
- `sku`: SKU único
- `category`: Relación con Category
- `price`: Precio de venta
- `cost`: Costo del producto
- `stock`: Cantidad en inventario
- `min_stock`: Stock mínimo para alertas
- `image`: Imagen del producto
- `is_active`: Estado

### InventoryMovement (inventory.models.InventoryMovement)
- `product`: Relación con Product
- `movement_type`: Tipo (in, out, adjustment)
- `quantity`: Cantidad del movimiento
- `previous_stock`: Stock anterior
- `new_stock`: Stock nuevo
- `reason`: Razón del movimiento
- `user`: Usuario que realizó el movimiento

### Sale (sales.models.Sale)
- `sale_number`: Número único de venta
- `customer`: Relación con Customer (opcional)
- `user`: Cajero que realizó la venta
- `subtotal`, `tax`, `discount`, `total`: Montos
- `payment_method`: Método de pago (cash, card, transfer)
- `status`: Estado (pending, completed, cancelled)
- `notes`: Notas adicionales

### SaleItem (sales.models.SaleItem)
- `sale`: Relación con Sale
- `product`: Relación con Product
- `quantity`: Cantidad vendida
- `unit_price`: Precio unitario al momento de la venta
- `subtotal`: Subtotal del item

## URLs Principales

```
/                           → Redirige al dashboard
/admin/                     → Panel de administración de Django
/users/login/              → Página de login
/users/logout/             → Cerrar sesión
/users/profile/            → Perfil del usuario

/sales/dashboard/          → Dashboard principal
/sales/pos/                → Punto de venta
/sales/                    → Lista de ventas
/sales/<id>/               → Detalle de venta
/sales/create/             → Crear venta (AJAX)
/sales/<id>/cancel/        → Cancelar venta

/products/                 → Lista de productos
/products/create/          → Crear producto
/products/<id>/edit/       → Editar producto
/products/<id>/delete/     → Eliminar producto
/products/search-barcode/  → Buscar por código de barras (AJAX)

/customers/                → Lista de clientes
/customers/create/         → Crear cliente
/customers/<id>/edit/      → Editar cliente
/customers/<id>/delete/    → Eliminar cliente

/inventory/                → Historial de movimientos
/inventory/adjust/         → Ajustar inventario
/inventory/low-stock/      → Productos con stock bajo
```

## Características Técnicas

### Backend
- **Framework**: Django 4.2
- **Base de datos**: SQLite (desarrollo) / PostgreSQL (producción)
- **Autenticación**: Sistema de usuarios personalizado con roles
- **ORM**: Django ORM para todas las operaciones de BD

### Frontend
- **Framework CSS**: Bootstrap 5.3
- **Iconos**: Bootstrap Icons
- **JavaScript**: Vanilla JS para interactividad
- **AJAX**: Fetch API para operaciones asíncronas

### Seguridad
- Protección CSRF en todos los formularios
- Autenticación requerida en todas las vistas
- Control de acceso basado en roles
- Validación de datos en modelos y vistas
- Soft delete para mantener integridad referencial

### Funcionalidades Especiales

#### Lector de Código de Barras
- Detección automática de entrada
- Búsqueda instantánea de productos
- Agregado automático al carrito
- Compatible con lectores USB estándar

#### Gestión de Inventario
- Registro automático de movimientos en ventas
- Historial completo de cambios
- Alertas de stock bajo
- Ajustes manuales con justificación

#### Sistema de Ventas
- Cálculo automático de IVA (16%)
- Soporte para descuentos
- Múltiples métodos de pago
- Cancelación con restauración de inventario
- Generación de número de venta único

## Flujo de Datos

### Proceso de Venta
1. Usuario accede al POS
2. Escanea o busca productos
3. Productos se agregan al carrito
4. Selecciona cliente (opcional) y método de pago
5. Completa la venta
6. Sistema:
   - Crea registro de venta
   - Crea items de venta
   - Reduce stock de productos
   - Registra movimientos de inventario
   - Calcula totales con IVA

### Proceso de Ajuste de Inventario
1. Usuario accede a ajustar inventario
2. Selecciona producto y tipo de movimiento
3. Ingresa cantidad y razón
4. Sistema:
   - Actualiza stock del producto
   - Registra movimiento de inventario
   - Guarda stock anterior y nuevo

## Configuración de Producción

### Variables de Entorno Recomendadas
```python
DEBUG = False
SECRET_KEY = 'tu-clave-secreta-segura'
ALLOWED_HOSTS = ['tu-dominio.com']
DATABASE_URL = 'postgresql://...'
```

### Servidor Web
- Gunicorn como servidor WSGI
- Nginx como proxy reverso
- Certificado SSL para HTTPS

### Base de Datos
- PostgreSQL 12+ recomendado
- Respaldos automáticos diarios
- Índices en campos de búsqueda frecuente

## Mantenimiento

### Tareas Diarias
- Revisar logs de errores
- Verificar ventas del día
- Monitorear stock bajo

### Tareas Semanales
- Respaldo de base de datos
- Revisión de reportes
- Actualización de precios

### Tareas Mensuales
- Limpieza de archivos temporales
- Análisis de tendencias
- Actualización de dependencias

## Extensiones Futuras Sugeridas

1. **Reportes Avanzados**
   - Gráficos de ventas
   - Análisis de productos más vendidos
   - Reportes de rentabilidad

2. **Impresión de Tickets**
   - Generación de PDF
   - Impresión térmica
   - Envío por email

3. **Multi-tienda**
   - Gestión de múltiples sucursales
   - Transferencias entre tiendas
   - Consolidación de reportes

4. **API REST**
   - Django REST Framework
   - Integración con apps móviles
   - Sincronización en tiempo real

5. **Notificaciones**
   - Alertas de stock bajo por email
   - Notificaciones de ventas
   - Recordatorios de tareas

## Soporte y Contribuciones

Para reportar problemas o sugerir mejoras, por favor consulta el README.md principal.
