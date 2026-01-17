# 🔐 API de Autenticación - MindSpace

## Endpoints Implementados

### Base URL
```
http://localhost:8000/api
```

---

## 1. Autenticación y Usuarios

### 🔹 Registro de usuario

**POST** `  

Crea una nueva cuenta de usuario.

**Request:**
```json
{
  "username": "jose",
  "email": "jose@mail.com",
  "password": "********",
  "password2": "********"
}
```

**Response (201 Created):**
```json
{
  "message": "Usuario creado correctamente",
  "user": {
    "id": 1,
    "username": "jose",
    "email": "jose@mail.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

---

### 🔹 Inicio de sesión

**POST** `/api/auth/login/`

Autentica al usuario y genera tokens JWT.

**Request:**
```json
{
  "username": "jose",
  "password": "********"
}
```

**Response (200 OK):**
```json
{
  "message": "Inicio de sesión exitoso",
  "user": {
    "id": 1,
    "username": "jose",
    "email": "jose@mail.com"
  },
  "tokens": {
    "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
  }
}
```

**Response (401 Unauthorized):**
```json
{
  "error": "Credenciales inválidas"
}
```

---

### 🔹 Cierre de sesión

**POST** `/api/auth/logout/`

Finaliza la sesión del usuario invalidando el refresh token.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response (200 OK):**
```json
{
  "message": "Cierre de sesión exitoso"
}
```

---

### 🔹 Renovar token de acceso

**POST** `/api/auth/token/refresh/`

Obtiene un nuevo access token usando el refresh token.

**Request:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response (200 OK):**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

---

### 🔹 Perfil de usuario

**GET** `/api/users/me/`

Obtiene la información del usuario autenticado.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "jose",
  "email": "jose@mail.com",
  "first_name": "José",
  "last_name": "García",
  "date_joined": "2026-01-15T20:00:00Z"
}
```

---

**PUT/PATCH** `/api/users/me/`

Actualiza la información del usuario autenticado.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "first_name": "José",
  "last_name": "García",
  "email": "jose.nuevo@mail.com"
}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "jose",
  "email": "jose.nuevo@mail.com",
  "first_name": "José",
  "last_name": "García",
  "date_joined": "2026-01-15T20:00:00Z"
}
```

---

## 🔒 Autenticación

Todos los endpoints protegidos requieren un token JWT en el header:

```
Authorization: Bearer {access_token}
```

### Configuración de Tokens

- **Access Token**: Válido por 1 hora
- **Refresh Token**: Válido por 7 días
- Los refresh tokens se rotan automáticamente al renovar
- Los tokens antiguos se agregan a la blacklist

---

## 📝 Errores Comunes

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 400 Bad Request
```json
{
  "username": ["Este campo es requerido."],
  "password": ["Las contraseñas no coinciden."]
}
```

### 403 Forbidden
```json
{
  "detail": "No tiene permiso para realizar esta acción."
}
```

---

## 🧪 Ejemplo de uso con cURL

### Registro
```bash
curl -X POST http://localhost:8000/api/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "jose",
    "email": "jose@mail.com",
    "password": "password123",
    "password2": "password123"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "jose",
    "password": "password123"
  }'
```

### Obtener perfil
```bash
curl -X GET http://localhost:8000/api/users/me/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Logout
```bash
curl -X POST http://localhost:8000/api/auth/logout/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "refresh_token": "{tu_refresh_token}"
  }'
```

---

## 2. Gestión Académica - Materias (CRUD)

Todos los endpoints de materias requieren autenticación JWT.

⚠️ **IMPORTANTE**: Todas las URLs deben terminar con `/` (barra diagonal)

### 🔹 Listar todas las materias del usuario

**GET** `/api/materias/`

Obtiene todas las materias del usuario autenticado.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Query Parameters (opcionales):**
- `activo=true` - Filtrar solo materias activas
- `activo=false` - Filtrar solo materias inactivas
- `semestre=2024-1` - Filtrar por semestre

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "nombre": "Cálculo Diferencial",
    "codigo": "MAT101",
    "descripcion": "Introducción al cálculo diferencial",
    "profesor": "Dr. Juan Pérez",
    "creditos": 4,
    "semestre": "2024-1",
    "color": "#3B82F6",
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "fecha_actualizacion": "2026-01-15T20:00:00Z",
    "activo": true
  },
  {
    "id": 2,
    "nombre": "Programación Web",
    "codigo": "INF202",
    "descripcion": "Desarrollo de aplicaciones web",
    "profesor": "Ing. María González",
    "creditos": 3,
    "semestre": "2024-1",
    "color": "#10B981",
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:05:00Z",
    "fecha_actualizacion": "2026-01-15T20:05:00Z",
    "activo": true
  }
]
```

---

### 🔹 Crear nueva materia

**POST** `/api/materias/`

Crea una nueva materia para el usuario autenticado.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "nombre": "Cálculo Diferencial",
  "codigo": "MAT101",
  "descripcion": "Introducción al cálculo diferencial",
  "profesor": "Dr. Juan Pérez",
  "creditos": 4,
  "semestre": "2024-1",
  "color": "#3B82F6"
}
```

**Campos requeridos:**
- `nombre` (string) - Nombre de la materia

**Campos opcionales:**
- `codigo` (string) - Código de la materia
- `descripcion` (text) - Descripción detallada
- `profesor` (string) - Nombre del profesor
- `creditos` (integer) - Número de créditos (0-20)
- `semestre` (string) - Semestre actual
- `color` (string) - Color hexadecimal (#FFFFFF)
- `activo` (boolean) - Estado activo (default: true)

**Response (201 Created):**
```json
{
  "message": "Materia creada exitosamente",
  "materia": {
    "id": 1,
    "nombre": "Cálculo Diferencial",
    "codigo": "MAT101",
    "descripcion": "Introducción al cálculo diferencial",
    "profesor": "Dr. Juan Pérez",
    "creditos": 4,
    "semestre": "2024-1",
    "color": "#3B82F6",
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "fecha_actualizacion": "2026-01-15T20:00:00Z",
    "activo": true
  }
}
```

---

### 🔹 Obtener una materia específica

**GET** `/api/materias/{id}/`

Obtiene los detalles de una materia específica.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "nombre": "Cálculo Diferencial",
  "codigo": "MAT101",
  "descripcion": "Introducción al cálculo diferencial",
  "profesor": "Dr. Juan Pérez",
  "creditos": 4,
  "semestre": "2024-1",
  "color": "#3B82F6",
  "usuario": 1,
  "usuario_username": "jose",
  "fecha_creacion": "2026-01-15T20:00:00Z",
  "fecha_actualizacion": "2026-01-15T20:00:00Z",
  "activo": true
}
```

---

### 🔹 Actualizar materia completamente

**PUT** `/api/materias/{id}/`

Actualiza todos los campos de una materia.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "nombre": "Cálculo Diferencial e Integral",
  "codigo": "MAT101",
  "descripcion": "Curso completo de cálculo",
  "profesor": "Dr. Juan Pérez Rodríguez",
  "creditos": 5,
  "semestre": "2024-2",
  "color": "#6366F1"
}
```

**Response (200 OK):**
```json
{
  "message": "Materia actualizada exitosamente",
  "materia": {
    "id": 1,
    "nombre": "Cálculo Diferencial e Integral",
    "codigo": "MAT101",
    "descripcion": "Curso completo de cálculo",
    "profesor": "Dr. Juan Pérez Rodríguez",
    "creditos": 5,
    "semestre": "2024-2",
    "color": "#6366F1",
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "fecha_actualizacion": "2026-01-15T21:30:00Z",
    "activo": true
  }
}
```

---

### 🔹 Actualizar materia parcialmente

**PATCH** `/api/materias/{id}/`

Actualiza solo los campos especificados de una materia.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "profesor": "Dr. Carlos Mendoza",
  "color": "#EF4444"
}
```

**Response (200 OK):**
```json
{
  "message": "Materia actualizada exitosamente",
  "materia": {
    "id": 1,
    "nombre": "Cálculo Diferencial",
    "codigo": "MAT101",
    "descripcion": "Introducción al cálculo diferencial",
    "profesor": "Dr. Carlos Mendoza",
    "creditos": 4,
    "semestre": "2024-1",
    "color": "#EF4444",
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "fecha_actualizacion": "2026-01-15T21:45:00Z",
    "activo": true
  }
}
```

---

### 🔹 Eliminar materia (Soft Delete)

**DELETE** `/api/materias/{id}/`

Marca la materia como inactiva (no la elimina de la base de datos).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Materia eliminada exitosamente",
  "id": 1
}
```

---

### 🔹 Restaurar materia eliminada

**POST** `/api/materias/{id}/restaurar/`

Reactiva una materia previamente marcada como inactiva.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Materia restaurada exitosamente",
  "materia": {
    "id": 1,
    "nombre": "Cálculo Diferencial",
    "activo": true,
    ...
  }
}
```

---

### 🔹 Eliminar materia permanentemente

**DELETE** `/api/materias/{id}/eliminar_permanente/`

Elimina permanentemente la materia de la base de datos (no se puede recuperar).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Materia \"Cálculo Diferencial\" eliminada permanentemente"
}
```

---

### 🔹 Estadísticas de materias

**GET** `/api/materias/estadisticas/`

Obtiene estadísticas de las materias del usuario.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "total": 10,
  "activas": 8,
  "inactivas": 2,
  "total_creditos": 32,
  "por_semestre": {
    "2024-1": 5,
    "2024-2": 3,
    "Sin semestre": 0
  }
}
```

---

## 🧪 Ejemplos con cURL - Materias

### Crear una materia
```bash
curl -X POST http://localhost:8000/api/materias/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Cálculo Diferencial",
    "codigo": "MAT101",
    "profesor": "Dr. Juan Pérez",
    "creditos": 4,
    "semestre": "2024-1",
    "color": "#3B82F6"
  }'
```

### Listar materias
```bash
curl -X GET http://localhost:8000/api/materias/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Listar solo materias activas
```bash
curl -X GET "http://localhost:8000/api/materias/?activo=true" \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener una materia
```bash
curl -X GET http://localhost:8000/api/materias/1/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Actualizar materia (PATCH)
```bash
curl -X PATCH http://localhost:8000/api/materias/1/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "profesor": "Dr. Carlos Mendoza",
    "creditos": 5
  }'
```

### Eliminar materia
```bash
curl -X DELETE http://localhost:8000/api/materias/1/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener estadísticas
```bash
curl -X GET http://localhost:8000/api/materias/estadisticas/ \
  -H "Authorization: Bearer {tu_access_token}"
```

---

## 3. Gestión Académica - Temas (CRUD)

Todos los endpoints de temas requieren autenticación JWT.

⚠️ **IMPORTANTE**: Todas las URLs deben terminar con `/` (barra diagonal)

### 🔹 Listar todos los temas del usuario

**GET** `/api/temas/`

Obtiene todos los temas del usuario autenticado.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Query Parameters (opcionales):**
- `materia_id=1` - Filtrar temas por materia específica
- `completado=true` - Filtrar solo temas completados
- `completado=false` - Filtrar solo temas pendientes
- `activo=true` - Filtrar solo temas activos

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "titulo": "Límites y continuidad",
    "orden": 1,
    "materia": 1,
    "materia_nombre": "Cálculo Diferencial",
    "completado": true,
    "porcentaje_avance": 100,
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "activo": true
  },
  {
    "id": 2,
    "titulo": "Derivadas",
    "orden": 2,
    "materia": 1,
    "materia_nombre": "Cálculo Diferencial",
    "completado": false,
    "porcentaje_avance": 45,
    "fecha_creacion": "2026-01-15T20:05:00Z",
    "activo": true
  }
]
```

---

### 🔹 Listar temas por materia

**GET** `/api/temas/?materia_id={id}`

Obtiene todos los temas de una materia específica.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Ejemplo:**
```bash
GET /api/temas/?materia_id=1
```

---

### 🔹 Crear nuevo tema

**POST** `/api/temas/`

Crea un nuevo tema para una materia.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "titulo": "Límites y continuidad",
  "descripcion": "Introducción a los conceptos de límites",
  "orden": 1,
  "materia": 1,
  "contenido": "Notas sobre límites...",
  "recursos_url": "https://ejemplo.com/recursos",
  "completado": false,
  "porcentaje_avance": 0
}
```

**Campos requeridos:**
- `titulo` (string) - Título del tema
- `materia` (integer) - ID de la materia a la que pertenece

**Campos opcionales:**
- `descripcion` (text) - Descripción del tema
- `orden` (integer) - Orden de aparición (default: 0)
- `contenido` (text) - Contenido/notas del tema
- `recursos_url` (url) - URL de recursos adicionales
- `completado` (boolean) - Estado de completado (default: false)
- `porcentaje_avance` (integer) - Porcentaje de 0 a 100 (default: 0)
- `activo` (boolean) - Estado activo (default: true)

**Response (201 Created):**
```json
{
  "message": "Tema creado exitosamente",
  "tema": {
    "id": 1,
    "titulo": "Límites y continuidad",
    "descripcion": "Introducción a los conceptos de límites",
    "orden": 1,
    "materia": 1,
    "materia_nombre": "Cálculo Diferencial",
    "materia_codigo": "MAT101",
    "contenido": "Notas sobre límites...",
    "recursos_url": "https://ejemplo.com/recursos",
    "completado": false,
    "porcentaje_avance": 0,
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "fecha_actualizacion": "2026-01-15T20:00:00Z",
    "fecha_completado": null,
    "activo": true
  }
}
```

---

### 🔹 Obtener un tema específico

**GET** `/api/temas/{id}/`

Obtiene los detalles de un tema específico.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "id": 1,
  "titulo": "Límites y continuidad",
  "descripcion": "Introducción a los conceptos de límites",
  "orden": 1,
  "materia": 1,
  "materia_nombre": "Cálculo Diferencial",
  "materia_codigo": "MAT101",
  "contenido": "Notas sobre límites...",
  "recursos_url": "https://ejemplo.com/recursos",
  "completado": false,
  "porcentaje_avance": 0,
  "usuario": 1,
  "usuario_username": "jose",
  "fecha_creacion": "2026-01-15T20:00:00Z",
  "fecha_actualizacion": "2026-01-15T20:00:00Z",
  "fecha_completado": null,
  "activo": true
}
```

---

### 🔹 Actualizar tema completamente

**PUT** `/api/temas/{id}/`

Actualiza todos los campos de un tema.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "titulo": "Límites, continuidad y derivabilidad",
  "descripcion": "Conceptos fundamentales del cálculo",
  "orden": 1,
  "materia": 1,
  "contenido": "Notas actualizadas...",
  "recursos_url": "https://ejemplo.com/nuevos-recursos",
  "completado": true,
  "porcentaje_avance": 100
}
```

**Response (200 OK):**
```json
{
  "message": "Tema actualizado exitosamente",
  "tema": {
    "id": 1,
    "titulo": "Límites, continuidad y derivabilidad",
    "descripcion": "Conceptos fundamentales del cálculo",
    "orden": 1,
    "materia": 1,
    "materia_nombre": "Cálculo Diferencial",
    "materia_codigo": "MAT101",
    "contenido": "Notas actualizadas...",
    "recursos_url": "https://ejemplo.com/nuevos-recursos",
    "completado": true,
    "porcentaje_avance": 100,
    "usuario": 1,
    "usuario_username": "jose",
    "fecha_creacion": "2026-01-15T20:00:00Z",
    "fecha_actualizacion": "2026-01-15T22:00:00Z",
    "fecha_completado": "2026-01-15T22:00:00Z",
    "activo": true
  }
}
```

---

### 🔹 Actualizar tema parcialmente

**PATCH** `/api/temas/{id}/`

Actualiza solo los campos especificados de un tema.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Request:**
```json
{
  "porcentaje_avance": 75,
  "contenido": "Actualización de notas..."
}
```

**Response (200 OK):**
```json
{
  "message": "Tema actualizado exitosamente",
  "tema": {
    "id": 1,
    "titulo": "Límites y continuidad",
    "porcentaje_avance": 75,
    "contenido": "Actualización de notas...",
    ...
  }
}
```

---

### 🔹 Eliminar tema (Soft Delete)

**DELETE** `/api/temas/{id}/`

Marca el tema como inactivo (no lo elimina de la base de datos).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Tema eliminado exitosamente",
  "id": 1
}
```

---

### 🔹 Marcar tema como completado

**POST** `/api/temas/{id}/marcar_completado/`

Marca un tema como completado (establece completado=true y porcentaje_avance=100).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Tema marcado como completado",
  "tema": {
    "id": 1,
    "titulo": "Límites y continuidad",
    "completado": true,
    "porcentaje_avance": 100,
    "fecha_completado": "2026-01-15T22:00:00Z",
    ...
  }
}
```

---

### 🔹 Marcar tema como pendiente

**POST** `/api/temas/{id}/marcar_pendiente/`

Marca un tema como pendiente (establece completado=false).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Tema marcado como pendiente",
  "tema": {
    "id": 1,
    "titulo": "Límites y continuidad",
    "completado": false,
    "fecha_completado": null,
    ...
  }
}
```

---

### 🔹 Restaurar tema eliminado

**POST** `/api/temas/{id}/restaurar/`

Reactiva un tema previamente marcado como inactivo.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Tema restaurado exitosamente",
  "tema": {
    "id": 1,
    "titulo": "Límites y continuidad",
    "activo": true,
    ...
  }
}
```

---

### 🔹 Eliminar tema permanentemente

**DELETE** `/api/temas/{id}/eliminar_permanente/`

Elimina permanentemente el tema de la base de datos (no se puede recuperar).

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "message": "Tema \"Límites y continuidad\" eliminado permanentemente"
}
```

---

### 🔹 Obtener temas agrupados por materia

**GET** `/api/temas/por_materia/`

Obtiene todos los temas agrupados por materia.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
[
  {
    "materia_id": 1,
    "materia_nombre": "Cálculo Diferencial",
    "materia_codigo": "MAT101",
    "total_temas": 5,
    "temas_completados": 3,
    "temas": [
      {
        "id": 1,
        "titulo": "Límites y continuidad",
        "orden": 1,
        "completado": true,
        "porcentaje_avance": 100,
        ...
      },
      ...
    ]
  },
  {
    "materia_id": 2,
    "materia_nombre": "Programación Web",
    "materia_codigo": "INF202",
    "total_temas": 8,
    "temas_completados": 2,
    "temas": [...]
  }
]
```

---

### 🔹 Estadísticas de temas

**GET** `/api/temas/estadisticas/`

Obtiene estadísticas de los temas del usuario.

**Headers:**
```
Authorization: Bearer {access_token}
```

**Response (200 OK):**
```json
{
  "total": 20,
  "completados": 12,
  "pendientes": 8,
  "porcentaje_completado": 60.0,
  "promedio_avance": 73.5
}
```

---

## 🧪 Ejemplos con cURL - Temas

### Crear un tema
```bash
curl -X POST http://localhost:8000/api/temas/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Límites y continuidad",
    "descripcion": "Introducción a los conceptos de límites",
    "orden": 1,
    "materia": 1,
    "porcentaje_avance": 0
  }'
```

### Listar todos los temas
```bash
curl -X GET http://localhost:8000/api/temas/ \
  -H "Authorization: Bearer {tu_access_token}"
```


### Listar temas de una materia específica
```bash
curl -X GET "http://localhost:8000/api/temas/?materia_id=1" \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener un tema
```bash
curl -X GET http://localhost:8000/api/temas/1/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Actualizar tema (PATCH)
```bash
curl -X PATCH http://localhost:8000/api/temas/1/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "porcentaje_avance": 75,
    "contenido": "Notas actualizadas..."
  }'
```

### Marcar como completado
```bash
curl -X POST http://localhost:8000/api/temas/1/marcar_completado/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Eliminar tema
```bash
curl -X DELETE http://localhost:8000/api/temas/1/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener temas por materia
```bash
curl -X GET http://localhost:8000/api/temas/por_materia/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener estadísticas
```bash
curl -X GET http://localhost:8000/api/temas/estadisticas/ \
  -H "Authorization: Bearer {tu_access_token}"
```

---

## 4. Gestión Académica - Apuntes (CRUD) 📝

Los apuntes permiten tomar notas organizadas por tema, con prioridades, etiquetas y favoritos.

### 🔹 Crear Apunte

**POST** `/api/apuntes/`

Crea un nuevo apunte asociado a un tema.

**Request:**
```json
{
  "titulo": "Fórmulas de derivadas",
  "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x",
  "tema": 1,
  "etiquetas": "matemáticas,fórmulas,derivadas",
  "prioridad": "alta",
  "es_favorito": true,
  "archivo_url": "https://drive.google.com/file/d/abc123"
}
```

**Response (201 Created):**
```json
{
  "message": "Apunte creado exitosamente",
  "apunte": {
    "id": 1,
    "titulo": "Fórmulas de derivadas",
    "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x",
    "tema": 1,
    "tema_titulo": "Cálculo Diferencial",
    "materia_nombre": "Matemáticas Avanzadas",
    "materia_id": 1,
    "etiquetas": "matemáticas,fórmulas,derivadas",
    "etiquetas_list": ["matemáticas", "fórmulas", "derivadas"],
    "prioridad": "alta",
    "es_favorito": true,
    "archivo_url": "https://drive.google.com/file/d/abc123",
    "usuario": 1,
    "activo": true,
    "fecha_creacion": "2025-06-15T10:30:00Z",
    "fecha_actualizacion": "2025-06-15T10:30:00Z"
  }
}
```

---

### 🔹 Listar Apuntes

**GET** `/api/apuntes/`

Obtiene todos los apuntes del usuario autenticado.

**Query Parameters:**
- `tema_id` - Filtrar por tema
- `materia_id` - Filtrar por materia
- `prioridad` - Filtrar por prioridad (baja, media, alta)
- `favorito` - Filtrar favoritos (true/false)
- `activo` - Filtrar por estado (true/false)
- `search` - Buscar en título, contenido o etiquetas
- `etiqueta` - Filtrar por etiqueta específica

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "titulo": "Fórmulas de derivadas",
    "tema": 1,
    "tema_titulo": "Cálculo Diferencial",
    "materia_nombre": "Matemáticas Avanzadas",
    "prioridad": "alta",
    "es_favorito": true,
    "etiquetas_list": ["matemáticas", "fórmulas", "derivadas"],
    "fecha_creacion": "2025-06-15T10:30:00Z"
  },
  {
    "id": 2,
    "titulo": "Ejemplos de integrales",
    "tema": 2,
    "tema_titulo": "Cálculo Integral",
    "materia_nombre": "Matemáticas Avanzadas",
    "prioridad": "media",
    "es_favorito": false,
    "etiquetas_list": ["matemáticas", "integrales", "ejemplos"],
    "fecha_creacion": "2025-06-15T11:00:00Z"
  }
]
```

---

### 🔹 Obtener Apunte por ID

**GET** `/api/apuntes/{id}/`

Obtiene un apunte específico con todos sus detalles.

**Response (200 OK):**
```json
{
  "id": 1,
  "titulo": "Fórmulas de derivadas",
  "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x",
  "tema": 1,
  "tema_titulo": "Cálculo Diferencial",
  "materia_nombre": "Matemáticas Avanzadas",
  "materia_id": 1,
  "etiquetas": "matemáticas,fórmulas,derivadas",
  "etiquetas_list": ["matemáticas", "fórmulas", "derivadas"],
  "prioridad": "alta",
  "es_favorito": true,
  "archivo_url": "https://drive.google.com/file/d/abc123",
  "usuario": 1,
  "activo": true,
  "fecha_creacion": "2025-06-15T10:30:00Z",
  "fecha_actualizacion": "2025-06-15T10:30:00Z"
}
```

---

### 🔹 Actualizar Apunte (Completo)

**PUT** `/api/apuntes/{id}/`

Actualiza todos los campos de un apunte.

**Request:**
```json
{
  "titulo": "Fórmulas de derivadas - Actualizado",
  "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x\nd/dx(sin x) = cos x",
  "tema": 1,
  "etiquetas": "matemáticas,fórmulas,derivadas,trigonometría",
  "prioridad": "alta",
  "es_favorito": true,
  "archivo_url": "https://drive.google.com/file/d/xyz789"
}
```

**Response (200 OK):**
```json
{
  "message": "Apunte actualizado exitosamente",
  "apunte": {
    "id": 1,
    "titulo": "Fórmulas de derivadas - Actualizado",
    "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x\nd/dx(sin x) = cos x",
    "tema": 1,
    "tema_titulo": "Cálculo Diferencial",
    "materia_nombre": "Matemáticas Avanzadas",
    "materia_id": 1,
    "etiquetas": "matemáticas,fórmulas,derivadas,trigonometría",
    "etiquetas_list": ["matemáticas", "fórmulas", "derivadas", "trigonometría"],
    "prioridad": "alta",
    "es_favorito": true,
    "archivo_url": "https://drive.google.com/file/d/xyz789",
    "usuario": 1,
    "activo": true,
    "fecha_creacion": "2025-06-15T10:30:00Z",
    "fecha_actualizacion": "2025-06-15T12:00:00Z"
  }
}
```

---

### 🔹 Actualizar Apunte (Parcial)

**PATCH** `/api/apuntes/{id}/`

Actualiza solo los campos especificados.

**Request:**
```json
{
  "prioridad": "baja",
  "es_favorito": false
}
```

**Response (200 OK):**
```json
{
  "message": "Apunte actualizado exitosamente",
  "apunte": {
    "id": 1,
    "titulo": "Fórmulas de derivadas - Actualizado",
    "contenido": "d/dx(x^n) = nx^(n-1)...",
    "prioridad": "baja",
    "es_favorito": false,
    "fecha_actualizacion": "2025-06-15T14:00:00Z"
  }
}
```

---

### 🔹 Eliminar Apunte (Soft Delete)

**DELETE** `/api/apuntes/{id}/`

Elimina un apunte (lo marca como inactivo, no lo borra físicamente).

**Response (200 OK):**
```json
{
  "message": "Apunte eliminado exitosamente",
  "id": 1
}
```

---

### 🔹 Marcar como Favorito

**POST** `/api/apuntes/{id}/marcar_favorito/`

Marca un apunte como favorito.

**Response (200 OK):**
```json
{
  "message": "Apunte marcado como favorito",
  "apunte": {
    "id": 1,
    "titulo": "Fórmulas de derivadas",
    "es_favorito": true
  }
}
```

---

### 🔹 Desmarcar como Favorito

**POST** `/api/apuntes/{id}/desmarcar_favorito/`

Desmarca un apunte como favorito.

**Response (200 OK):**
```json
{
  "message": "Apunte desmarcado como favorito",
  "apunte": {
    "id": 1,
    "titulo": "Fórmulas de derivadas",
    "es_favorito": false
  }
}
```

---

### 🔹 Restaurar Apunte

**POST** `/api/apuntes/{id}/restaurar/`

Restaura un apunte que fue eliminado (soft delete).

**Response (200 OK):**
```json
{
  "message": "Apunte restaurado exitosamente",
  "apunte": {
    "id": 1,
    "titulo": "Fórmulas de derivadas",
    "activo": true
  }
}
```

---

### 🔹 Eliminar Permanentemente

**DELETE** `/api/apuntes/{id}/eliminar_permanente/`

Elimina un apunte permanentemente de la base de datos.

**Response (200 OK):**
```json
{
  "message": "Apunte \"Fórmulas de derivadas\" eliminado permanentemente"
}
```

---

### 🔹 Obtener Favoritos

**GET** `/api/apuntes/favoritos/`

Obtiene solo los apuntes marcados como favoritos.

**Response (200 OK):**
```json
[
  {
    "id": 1,
    "titulo": "Fórmulas de derivadas",
    "tema_titulo": "Cálculo Diferencial",
    "materia_nombre": "Matemáticas Avanzadas",
    "prioridad": "alta",
    "es_favorito": true,
    "fecha_creacion": "2025-06-15T10:30:00Z"
  },
  {
    "id": 3,
    "titulo": "Resumen de teoremas",
    "tema_titulo": "Álgebra Lineal",
    "materia_nombre": "Matemáticas",
    "prioridad": "media",
    "es_favorito": true,
    "fecha_creacion": "2025-06-16T09:00:00Z"
  }
]
```

---

### 🔹 Apuntes por Prioridad

**GET** `/api/apuntes/por_prioridad/`

Obtiene apuntes agrupados por nivel de prioridad.

**Response (200 OK):**
```json
{
  "alta": [
    {
      "id": 1,
      "titulo": "Fórmulas de derivadas",
      "tema_titulo": "Cálculo Diferencial",
      "prioridad": "alta",
      "es_favorito": true
    }
  ],
  "media": [
    {
      "id": 2,
      "titulo": "Ejemplos de integrales",
      "tema_titulo": "Cálculo Integral",
      "prioridad": "media",
      "es_favorito": false
    }
  ],
  "baja": []
}
```

---

### 🔹 Estadísticas de Apuntes

**GET** `/api/apuntes/estadisticas/`

Obtiene estadísticas generales de los apuntes del usuario.

**Response (200 OK):**
```json
{
  "total": 15,
  "favoritos": 5,
  "por_prioridad": {
    "alta": 3,
    "media": 8,
    "baja": 4
  },
  "por_tema": [
    {
      "tema_id": 1,
      "tema_titulo": "Cálculo Diferencial",
      "materia_nombre": "Matemáticas Avanzadas",
      "cantidad": 5
    },
    {
      "tema_id": 2,
      "tema_titulo": "Cálculo Integral",
      "materia_nombre": "Matemáticas Avanzadas",
      "cantidad": 3
    }
  ]
}
```

---

## Ejemplos de uso con cURL - Apuntes

### Crear apunte
```bash
curl -X POST http://localhost:8000/api/apuntes/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Fórmulas de derivadas",
    "contenido": "d/dx(x^n) = nx^(n-1)",
    "tema": 1,
    "etiquetas": "matemáticas,fórmulas",
    "prioridad": "alta",
    "es_favorito": true
  }'
```

### Listar todos los apuntes
```bash
curl -X GET http://localhost:8000/api/apuntes/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Listar apuntes de un tema específico
```bash
curl -X GET "http://localhost:8000/api/apuntes/?tema_id=1" \
  -H "Authorization: Bearer {tu_access_token}"
```

### Buscar apuntes por texto
```bash
curl -X GET "http://localhost:8000/api/apuntes/?search=derivadas" \
  -H "Authorization: Bearer {tu_access_token}"
```

### Filtrar por prioridad
```bash
curl -X GET "http://localhost:8000/api/apuntes/?prioridad=alta" \
  -H "Authorization: Bearer {tu_access_token}"
```

### Filtrar favoritos
```bash
curl -X GET "http://localhost:8000/api/apuntes/?favorito=true" \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener un apunte
```bash
curl -X GET http://localhost:8000/api/apuntes/1/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Actualizar apunte (PATCH)
```bash
curl -X PATCH http://localhost:8000/api/apuntes/1/ \
  -H "Authorization: Bearer {tu_access_token}" \
  -H "Content-Type: application/json" \
  -d '{
    "prioridad": "baja",
    "es_favorito": false
  }'
```

### Marcar como favorito
```bash
curl -X POST http://localhost:8000/api/apuntes/1/marcar_favorito/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Eliminar apunte
```bash
curl -X DELETE http://localhost:8000/api/apuntes/1/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener favoritos
```bash
curl -X GET http://localhost:8000/api/apuntes/favoritos/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener apuntes por prioridad
```bash
curl -X GET http://localhost:8000/api/apuntes/por_prioridad/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Obtener estadísticas
```bash
curl -X GET http://localhost:8000/api/apuntes/estadisticas/ \
  -H "Authorization: Bearer {tu_access_token}"
```

---

## 5. Funcionalidades Inteligentes con IA 🤖

Estas funcionalidades utilizan IA (OpenAI API) para generar contenido educativo automáticamente.

**Requisitos:**
- Configurar `OPENAI_API_KEY` en el archivo `.env`
- Tener créditos en tu cuenta de OpenAI

### 🔹 Generar Resumen Automático

**POST** `/api/apuntes/{id}/resumen/`

Genera un resumen conciso del contenido del apunte usando IA.

**Response (200 OK):**
```json
{
  "resumen": "Este apunte cubre las fórmulas fundamentales de derivadas:\n\n• Regla de la potencia: d/dx(x^n) = nx^(n-1)\n• Derivada de la exponencial: d/dx(e^x) = e^x\n• Derivada del logaritmo natural: d/dx(ln x) = 1/x\n\nEstas fórmulas son esenciales para el cálculo diferencial y se utilizan frecuentemente en problemas de optimización y análisis de funciones.",
  "apunte_id": 1,
  "apunte_titulo": "Fórmulas de derivadas"
}
```

**Error si no está configurada:**
```json
{
  "error": "La funcionalidad de IA no está configurada. Agrega OPENAI_API_KEY al archivo .env"
}
```

---

### 🔹 Generar Fichas de Estudio

**POST** `/api/apuntes/{id}/fichas/`

Genera fichas de estudio tipo pregunta-respuesta basadas en el contenido del apunte.

**Response (200 OK):**
```json
{
  "fichas": [
    {
      "pregunta": "¿Qué es la derivada de x^n?",
      "respuesta": "La derivada de x^n es nx^(n-1), aplicando la regla de la potencia."
    },
    {
      "pregunta": "¿Cuál es la derivada de e^x?",
      "respuesta": "La derivada de e^x es e^x. Es la única función que es su propia derivada."
    },
    {
      "pregunta": "¿Cómo se deriva ln(x)?",
      "respuesta": "La derivada de ln(x) es 1/x."
    },
    {
      "pregunta": "¿Para qué sirve la regla de la potencia?",
      "respuesta": "La regla de la potencia se utiliza para derivar funciones polinómicas de la forma x^n."
    },
    {
      "pregunta": "¿Qué relación existe entre la derivada de e^x y la función original?",
      "respuesta": "Son iguales, lo que hace que e^x sea una función especial en el cálculo."
    }
  ],
  "total_fichas": 5,
  "apunte_id": 1,
  "apunte_titulo": "Fórmulas de derivadas"
}
```

---

### 🔹 Generar Mapa Mental

**GET** `/api/temas/{id}/mapa-mental/`

Genera un mapa mental jerárquico del tema basado en su contenido y apuntes asociados.

**Response (200 OK):**
```json
{
  "tema_id": 1,
  "tema_titulo": "Cálculo Diferencial",
  "materia_nombre": "Matemáticas Avanzadas",
  "mapa_mental": {
    "nodo_principal": "Cálculo Diferencial",
    "subnodos": [
      {
        "titulo": "Definiciones Básicas",
        "descripcion": "Conceptos fundamentales del cálculo diferencial",
        "conceptos": [
          "Límites",
          "Continuidad",
          "Derivada como tasa de cambio"
        ]
      },
      {
        "titulo": "Reglas de Derivación",
        "descripcion": "Fórmulas y reglas para derivar funciones",
        "conceptos": [
          "Regla de la potencia",
          "Regla del producto",
          "Regla de la cadena"
        ]
      },
      {
        "titulo": "Funciones Elementales",
        "descripcion": "Derivadas de funciones básicas",
        "conceptos": [
          "Funciones polinómicas",
          "Funciones exponenciales",
          "Funciones logarítmicas",
          "Funciones trigonométricas"
        ]
      },
      {
        "titulo": "Aplicaciones",
        "descripcion": "Usos prácticos de las derivadas",
        "conceptos": [
          "Optimización",
          "Análisis de gráficas",
          "Problemas de física"
        ]
      }
    ]
  },
  "total_apuntes": 3
}
```

---

## Ejemplos de uso con cURL - Funcionalidades IA

### Generar resumen
```bash
curl -X POST http://localhost:8000/api/apuntes/1/resumen/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Generar fichas de estudio
```bash
curl -X POST http://localhost:8000/api/apuntes/1/fichas/ \
  -H "Authorization: Bearer {tu_access_token}"
```

### Generar mapa mental
```bash
curl -X GET http://localhost:8000/api/temas/1/mapa-mental/ \
  -H "Authorization: Bearer {tu_access_token}"
```

---

## ⚙️ Configuración de IA

Para habilitar las funcionalidades de IA, agrega estas líneas a tu archivo `.env`:

```properties
# OpenAI Configuration
OPENAI_API_KEY=tu-api-key-de-openai-aqui
OPENAI_MODEL=gpt-4o-mini
```

**Modelos recomendados:**
- `gpt-4o-mini` - Más económico, rápido y suficiente para estas tareas
- `gpt-4o` - Más potente pero más costoso
- `gpt-3.5-turbo` - Alternativa económica (puede ser menos preciso)

**Obtener API Key:**
1. Crear cuenta en https://platform.openai.com/
2. Ir a API Keys: https://platform.openai.com/api-keys
3. Crear nueva clave y copiarla al `.env`
4. Agregar créditos a tu cuenta

**Costos aproximados (enero 2026):**
- `gpt-4o-mini`: ~$0.15 USD por millón de tokens input, ~$0.60 por millón output
- Resumen de apunte: ~$0.001 USD
- Fichas de estudio: ~$0.002 USD
- Mapa mental: ~$0.003 USD

**Alternativas:**
Si no quieres usar OpenAI, puedes modificar `utils/ai_service.py` para usar:
- Anthropic Claude
- Google Gemini
- Llama local (Ollama)
- Cualquier API compatible con OpenAI

