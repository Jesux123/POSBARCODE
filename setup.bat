@echo off
REM Setup script for POS System (Windows)

echo =========================================
echo Sistema POS - Script de Instalacion
echo =========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python no esta instalado.
    echo Por favor instala Python 3.8 o superior.
    pause
    exit /b 1
)

echo Python encontrado
python --version
echo.

REM Create virtual environment
echo Creando entorno virtual...
python -m venv venv

REM Activate virtual environment
echo Activando entorno virtual...
call venv\Scripts\activate.bat

REM Upgrade pip
echo Actualizando pip...
python -m pip install --upgrade pip

REM Install dependencies
echo Instalando dependencias...
pip install -r requirements.txt

REM Create necessary directories
echo Creando directorios necesarios...
if not exist "media\products" mkdir media\products
if not exist "static" mkdir static
if not exist "staticfiles" mkdir staticfiles

REM Run migrations
echo Ejecutando migraciones de base de datos...
python manage.py makemigrations
python manage.py migrate

REM Create superuser
echo.
echo =========================================
echo Crear usuario administrador
echo =========================================
python manage.py createsuperuser

REM Collect static files
echo.
echo Recopilando archivos estaticos...
python manage.py collectstatic --noinput

echo.
echo =========================================
echo Instalacion completada!
echo =========================================
echo.
echo Para iniciar el servidor:
echo   1. Activa el entorno virtual: venv\Scripts\activate
echo   2. Ejecuta: python manage.py runserver
echo   3. Accede a: http://127.0.0.1:8000/
echo.
echo Panel de administracion: http://127.0.0.1:8000/admin/
echo.
pause
