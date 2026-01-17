# Backend MindSpace - Django + PostgreSQL

## 🚀 Configuración del Proyecto

### Requisitos
- Python 3.12.3
- PostgreSQL 16
- pip

### 📦 Instalación

1. **Activar el entorno virtual:**
```bash
source venv/bin/activate
```

2. **Instalar dependencias:**
```bash
pip install -r requirements.txt
```

3. **Configurar variables de entorno:**
```bash
cp .env.example .env
# Edita el archivo .env con tus credenciales
```

### 🗄️ Configuración de PostgreSQL

1. **Acceder a PostgreSQL:**
```bash
sudo -u postgres psql
```

2. **Crear base de datos y usuario:**
```sql
CREATE DATABASE mindspace_db;
CREATE USER tu_usuario WITH PASSWORD 'tu_password';
ALTER ROLE tu_usuario SET client_encoding TO 'utf8';
ALTER ROLE tu_usuario SET default_transaction_isolation TO 'read committed';
ALTER ROLE tu_usuario SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE mindspace_db TO tu_usuario;
\q
```

### 🏃 Iniciar el Proyecto Django

1. **Crear proyecto Django:**
```bash
django-admin startproject config .
```

2. **Ejecutar migraciones:**
```bash
python manage.py migrate
```

3. **Crear superusuario:**
```bash
python manage.py createsuperuser
```

4. **Iniciar servidor:**
```bash
python manage.py runserver
```

### 📚 Paquetes Instalados

- **Django 6.0.1** - Framework web
- **psycopg2-binary 2.9.11** - Adaptador PostgreSQL
- **djangorestframework 3.16.1** - API REST
- **djangorestframework-simplejwt 5.5.1** - Autenticación JWT
- **django-cors-headers 4.9.0** - Manejo de CORS
- **python-decouple 3.8** - Gestión de variables de entorno
- **Pillow 12.1.0** - Procesamiento de imágenes
- **openai 2.15.0** - Funcionalidades de IA

### 🤖 Configuración de IA (Opcional)

Para habilitar las funcionalidades inteligentes (resúmenes, fichas de estudio, mapas mentales):

1. **Obtener API Key de OpenAI:**
   - Crear cuenta en https://platform.openai.com/
   - Generar API Key en https://platform.openai.com/api-keys

2. **Configurar en .env:**
```properties
OPENAI_API_KEY=tu-api-key-aqui
OPENAI_MODEL=gpt-4o-mini
```

3. **Agregar créditos a tu cuenta de OpenAI**

**Nota:** Las funcionalidades de IA son opcionales. Si no configuras la API key, el resto de la aplicación funcionará normalmente.

### 🔧 Comandos Útiles

```bash
# Crear nueva app
python manage.py startapp nombre_app

# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Correr tests
python manage.py test

# Recolectar archivos estáticos
python manage.py collectstatic
```

### 📝 Notas

- El entorno virtual está en la carpeta `venv/`
- PostgreSQL está corriendo en el puerto 5432
- Asegúrate de mantener actualizado el archivo `.env` y nunca subirlo al repositorio

---

## 🔐 API de Autenticación

El proyecto incluye un sistema completo de autenticación con JWT. Ver documentación completa en [API_DOCS.md](./API_DOCS.md)

### Endpoints Disponibles:

#### Autenticación:
- **POST** `/api/auth/register/` - Registro de usuario
- **POST** `/api/auth/login/` - Inicio de sesión
- **POST** `/api/auth/logout/` - Cierre de sesión
- **POST** `/api/auth/token/refresh/` - Renovar access token
- **GET** `/api/users/me/` - Obtener perfil de usuario
- **PUT/PATCH** `/api/users/me/` - Actualizar perfil de usuario

#### Gestión Académica - Materias (CRUD):
- **GET** `/api/materias/` - Listar materias del usuario
- **POST** `/api/materias/` - Crear nueva materia
- **GET** `/api/materias/{id}/` - Obtener una materia
- **PUT** `/api/materias/{id}/` - Actualizar materia completamente
- **PATCH** `/api/materias/{id}/` - Actualizar materia parcialmente
- **DELETE** `/api/materias/{id}/` - Eliminar materia (soft delete)
- **POST** `/api/materias/{id}/restaurar/` - Restaurar materia eliminada
- **DELETE** `/api/materias/{id}/eliminar_permanente/` - Eliminar permanentemente
- **GET** `/api/materias/estadisticas/` - Estadísticas de materias

#### Gestión Académica - Temas (CRUD):
- **GET** `/api/temas/` - Listar temas del usuario
- **GET** `/api/temas/?materia_id={id}` - Listar temas por materia
- **POST** `/api/temas/` - Crear nuevo tema
- **GET** `/api/temas/{id}/` - Obtener un tema
- **PUT** `/api/temas/{id}/` - Actualizar tema completamente
- **PATCH** `/api/temas/{id}/` - Actualizar tema parcialmente
- **DELETE** `/api/temas/{id}/` - Eliminar tema (soft delete)
- **POST** `/api/temas/{id}/marcar_completado/` - Marcar como completado
- **POST** `/api/temas/{id}/marcar_pendiente/` - Marcar como pendiente
- **POST** `/api/temas/{id}/restaurar/` - Restaurar tema eliminado
- **DELETE** `/api/temas/{id}/eliminar_permanente/` - Eliminar permanentemente
- **GET** `/api/temas/por_materia/` - Obtener temas agrupados por materia
- **GET** `/api/temas/estadisticas/` - Estadísticas de temas

#### Gestión Académica - Apuntes (CRUD):
- **GET** `/api/apuntes/` - Listar apuntes del usuario
- **GET** `/api/apuntes/?tema_id={id}` - Listar apuntes por tema
- **POST** `/api/apuntes/` - Crear nuevo apunte
- **GET** `/api/apuntes/{id}/` - Obtener un apunte
- **PUT** `/api/apuntes/{id}/` - Actualizar apunte completamente
- **PATCH** `/api/apuntes/{id}/` - Actualizar apunte parcialmente
- **DELETE** `/api/apuntes/{id}/` - Eliminar apunte (soft delete)
- **POST** `/api/apuntes/{id}/marcar_favorito/` - Marcar como favorito
- **POST** `/api/apuntes/{id}/desmarcar_favorito/` - Desmarcar favorito
- **POST** `/api/apuntes/{id}/restaurar/` - Restaurar apunte eliminado
- **DELETE** `/api/apuntes/{id}/eliminar_permanente/` - Eliminar permanentemente
- **GET** `/api/apuntes/favoritos/` - Obtener solo favoritos
- **GET** `/api/apuntes/por_prioridad/` - Apuntes agrupados por prioridad
- **GET** `/api/apuntes/estadisticas/` - Estadísticas de apuntes

#### Funcionalidades Inteligentes con IA (requiere OpenAI API Key):
- **POST** `/api/apuntes/{id}/resumen/` - Generar resumen automático
- **POST** `/api/apuntes/{id}/fichas/` - Generar fichas de estudio
- **GET** `/api/temas/{id}/mapa-mental/` - Generar mapa mental del tema

### Probar la API:

```bash
# Ejecutar script de pruebas de autenticación
./test_api.sh

# Ejecutar script de pruebas de materias
./test_materias.sh

# Ejecutar script de pruebas de apuntes
./test_apuntes.sh

# O probar manualmente con curl
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "jose",
    "email": "jose@mail.com",
    "password": "password123",
    "password2": "password123"
  }'

# Crear una materia
curl -X POST http://localhost:8000/api/materias/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Cálculo Diferencial",
    "codigo": "MAT101",
    "creditos": 4
  }'

# Crear un apunte
curl -X POST http://localhost:8000/api/apuntes/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Fórmulas de derivadas",
    "contenido": "d/dx(x^n) = nx^(n-1)",
    "tema": 1,
    "etiquetas": "matemáticas,fórmulas",
    "prioridad": "alta"
  }'
```

