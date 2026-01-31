#!/bin/bash

# Setup script for POS System

echo "========================================="
echo "Sistema POS - Script de Instalación"
echo "========================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 no está instalado."
    echo "Por favor instala Python 3.8 o superior."
    exit 1
fi

echo "✓ Python 3 encontrado: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creando entorno virtual..."
python3 -m venv venv

# Activate virtual environment
echo "Activando entorno virtual..."
source venv/bin/activate

# Upgrade pip
echo "Actualizando pip..."
pip install --upgrade pip

# Install dependencies
echo "Instalando dependencias..."
pip install -r requirements.txt

# Create necessary directories
echo "Creando directorios necesarios..."
mkdir -p media/products
mkdir -p static
mkdir -p staticfiles

# Run migrations
echo "Ejecutando migraciones de base de datos..."
python manage.py makemigrations
python manage.py migrate

# Create superuser
echo ""
echo "========================================="
echo "Crear usuario administrador"
echo "========================================="
python manage.py createsuperuser

# Collect static files
echo ""
echo "Recopilando archivos estáticos..."
python manage.py collectstatic --noinput

echo ""
echo "========================================="
echo "¡Instalación completada!"
echo "========================================="
echo ""
echo "Para iniciar el servidor:"
echo "  1. Activa el entorno virtual: source venv/bin/activate"
echo "  2. Ejecuta: python manage.py runserver"
echo "  3. Accede a: http://127.0.0.1:8000/"
echo ""
echo "Panel de administración: http://127.0.0.1:8000/admin/"
echo ""
