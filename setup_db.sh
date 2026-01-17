#!/bin/bash

# Script para configurar PostgreSQL para MindSpace

echo "🗄️  Configurando PostgreSQL para MindSpace..."
echo ""

# Variables
DB_NAME="mindspace_db"
DB_USER="postgres"
DB_PASSWORD="postgres"

# Crear la base de datos
echo "Creando base de datos '$DB_NAME'..."
sudo -u postgres psql -c "CREATE DATABASE $DB_NAME;" 2>/dev/null

if [ $? -eq 0 ]; then
    echo "✅ Base de datos '$DB_NAME' creada exitosamente"
else
    echo "⚠️  La base de datos '$DB_NAME' ya existe o hubo un error"
fi

echo ""
echo "📝 Configuración completada!"
echo ""
echo "Ahora puedes:"
echo "1. Copiar el archivo .env.example a .env: cp .env.example .env"
echo "2. Editar .env con tu contraseña de PostgreSQL"
echo "3. Ejecutar las migraciones: python manage.py migrate"
echo "4. Crear un superusuario: python manage.py createsuperuser"
echo "5. Iniciar el servidor: python manage.py runserver"
