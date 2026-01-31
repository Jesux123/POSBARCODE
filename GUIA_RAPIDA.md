# Guía Rápida - Sistema POS

## Instalación Rápida

### Linux/Mac
```bash
chmod +x setup.sh
./setup.sh
```

### Windows
```cmd
setup.bat
```

## Iniciar el Sistema

### 1. Activar entorno virtual

**Linux/Mac:**
```bash
source venv/bin/activate
```

**Windows:**
```cmd
venv\Scripts\activate
```

### 2. Iniciar servidor
```bash
python manage.py runserver
```

### 3. Acceder al sistema
- Sistema: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## Configuración Inicial

### 1. Crear Categorías de Productos
1. Ir al panel de administración
2. Crear categorías (Ej: Bebidas, Alimentos, Electrónica)

### 2. Registrar Productos
1. Ir a **Productos** → **Nuevo Producto**
2. Completar información:
   - Nombre del producto
   - Código de barras (único)
   - SKU (único)
   - Categoría
   - Precio de venta
   - Costo
   - Stock inicial
   - Stock mínimo (para alertas)
   - Imagen (opcional)

### 3. Registrar Clientes
1. Ir a **Clientes** → **Nuevo Cliente**
2. Completar datos del cliente

### 4. Crear Usuarios Adicionales
1. Ir al panel de administración
2. Crear usuarios con roles:
   - **Desarrollador**: Acceso total
   - **Administrador**: Gestión completa
   - **Gerente**: Reportes e inventario
   - **Cajero**: Solo punto de venta

## Uso del Punto de Venta (POS)

### Método 1: Con Lector de Código de Barras

1. Ir a **Punto de Venta**
2. El cursor estará en el campo de código de barras
3. Escanear productos con el lector
4. Los productos se agregan automáticamente
5. Ajustar cantidades si es necesario
6. Seleccionar cliente (opcional)
7. Seleccionar método de pago
8. Clic en **Completar Venta**

### Método 2: Búsqueda Manual

1. Ir a **Punto de Venta**
2. Buscar producto por nombre en el campo de búsqueda
3. Hacer clic en el producto para agregarlo
4. Continuar con el proceso de venta

### Método 3: Entrada Manual de Código

1. Ir a **Punto de Venta**
2. Escribir el código de barras manualmente
3. Presionar Enter
4. El producto se agrega al carrito

## Gestión de Inventario

### Entrada de Mercancía
1. Ir a **Inventario** → **Ajustar Inventario**
2. Seleccionar producto
3. Tipo: **Entrada**
4. Cantidad a agregar
5. Razón del movimiento
6. Guardar

### Salida de Mercancía
1. Ir a **Inventario** → **Ajustar Inventario**
2. Seleccionar producto
3. Tipo: **Salida**
4. Cantidad a retirar
5. Razón del movimiento
6. Guardar

### Ajuste de Inventario
1. Ir a **Inventario** → **Ajustar Inventario**
2. Seleccionar producto
3. Tipo: **Ajuste**
4. Nueva cantidad total
5. Razón del ajuste
6. Guardar

## Reportes

### Ver Ventas del Día
- Dashboard muestra automáticamente las ventas del día actual

### Ver Productos con Stock Bajo
- Dashboard → Sección "Stock Bajo"
- O ir a **Inventario** → **Stock Bajo**

### Historial de Ventas
- Ir a **Ventas**
- Buscar por número de venta o cliente
- Filtrar por estado

### Historial de Movimientos de Inventario
- Ir a **Inventario**
- Ver todos los movimientos (entradas, salidas, ajustes)
- Filtrar por tipo de movimiento

## Cancelar una Venta

1. Ir a **Ventas**
2. Buscar la venta a cancelar
3. Hacer clic en **Ver Detalles**
4. Clic en **Cancelar Venta**
5. El inventario se restaura automáticamente

## Configuración del Lector de Código de Barras

### Requisitos
- Lector USB que emule teclado (la mayoría lo hacen)
- No requiere drivers especiales
- Plug and play

### Configuración Recomendada
1. Configurar el lector para agregar Enter al final
2. Esto permite agregar productos automáticamente
3. La mayoría de lectores vienen así por defecto

### Formatos Soportados
- EAN-13 (más común)
- EAN-8
- UPC-A
- Code 39
- Code 128

## Atajos de Teclado en POS

- **F2**: Enfocar campo de código de barras
- **F5**: Limpiar carrito
- **Enter**: Agregar producto (después de escanear)
- **Esc**: Cancelar operación

## Solución de Problemas

### El lector no funciona
1. Verificar que esté conectado correctamente
2. Probar en un editor de texto (debe escribir el código)
3. Verificar que el cursor esté en el campo correcto
4. Recargar la página del POS

### Producto no encontrado
1. Verificar que el código de barras esté registrado
2. Verificar que el producto esté activo
3. Revisar en **Productos** si existe

### Error de stock insuficiente
1. Verificar stock actual del producto
2. Ajustar inventario si es necesario
3. Revisar movimientos de inventario

### No puedo completar la venta
1. Verificar que haya productos en el carrito
2. Verificar conexión a internet (si aplica)
3. Revisar consola del navegador (F12) para errores

## Mejores Prácticas

### Diarias
- Revisar dashboard al inicio del día
- Verificar productos con stock bajo
- Procesar ventas regularmente

### Semanales
- Revisar reportes de ventas
- Ajustar inventario según sea necesario
- Actualizar precios si es necesario

### Mensuales
- Hacer respaldo de la base de datos
- Revisar productos sin movimiento
- Analizar tendencias de ventas

## Respaldo de Datos

### Crear respaldo
```bash
python manage.py dumpdata > backup.json
```

### Restaurar respaldo
```bash
python manage.py loaddata backup.json
```

## Soporte

Para más información, consulta el archivo README.md o contacta al administrador del sistema.
