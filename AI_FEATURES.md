# 🤖 Funcionalidades Inteligentes con IA - MindSpace

## Resumen de Implementación

Se han implementado **3 funcionalidades inteligentes** que utilizan IA (OpenAI) para mejorar la experiencia de estudio:

1. **Resumen Automático** - Genera resúmenes concisos de apuntes
2. **Fichas de Estudio** - Crea preguntas y respuestas para memorización
3. **Mapa Mental** - Estructura jerárquica visual de conceptos

---

## 📋 Requisitos

### 1. Cuenta de OpenAI
- Crear cuenta gratuita en https://platform.openai.com/
- Generar API Key en https://platform.openai.com/api-keys
- Agregar créditos (~$5 USD recomendado para empezar)

### 2. Configuración en `.env`
```properties
OPENAI_API_KEY=tu-api-key-aqui
OPENAI_MODEL=gpt-4o-mini
```

### 3. Dependencias Instaladas
```bash
pip install openai==2.15.0
```

---

## 🎯 Endpoints Implementados

### 1. Generar Resumen Automático

**Endpoint:** `POST /api/apuntes/{id}/resumen/`

**Descripción:** Analiza el contenido del apunte y genera un resumen conciso con los puntos clave.

**Uso:**
```bash
curl -X POST http://localhost:8000/api/apuntes/1/resumen/ \
  -H "Authorization: Bearer {token}"
```

**Respuesta:**
```json
{
  "resumen": "Texto resumido del apunte con viñetas y estructura clara",
  "apunte_id": 1,
  "apunte_titulo": "Fórmulas de derivadas"
}
```

**Características:**
- ✅ Máximo 200 palabras
- ✅ Formato con viñetas
- ✅ Captura puntos clave
- ✅ Lenguaje claro y conciso

---

### 2. Generar Fichas de Estudio

**Endpoint:** `POST /api/apuntes/{id}/fichas/`

**Descripción:** Crea entre 5-10 fichas tipo pregunta-respuesta para facilitar el repaso y memorización.

**Uso:**
```bash
curl -X POST http://localhost:8000/api/apuntes/1/fichas/ \
  -H "Authorization: Bearer {token}"
```

**Respuesta:**
```json
{
  "fichas": [
    {
      "pregunta": "¿Qué es X?",
      "respuesta": "Es..."
    },
    {
      "pregunta": "¿Para qué sirve Y?",
      "respuesta": "Sirve para..."
    }
  ],
  "total_fichas": 5,
  "apunte_id": 1,
  "apunte_titulo": "Fórmulas de derivadas"
}
```

**Características:**
- ✅ 5-10 fichas por apunte
- ✅ Preguntas variadas (definiciones, aplicaciones, comparaciones)
- ✅ Respuestas concisas
- ✅ Formato JSON estructurado

---

### 3. Generar Mapa Mental

**Endpoint:** `GET /api/temas/{id}/mapa-mental/`

**Descripción:** Analiza el tema y sus apuntes para crear una estructura jerárquica visual.

**Uso:**
```bash
curl -X GET http://localhost:8000/api/temas/1/mapa-mental/ \
  -H "Authorization: Bearer {token}"
```

**Respuesta:**
```json
{
  "tema_id": 1,
  "tema_titulo": "Cálculo Diferencial",
  "materia_nombre": "Matemáticas",
  "mapa_mental": {
    "nodo_principal": "Cálculo Diferencial",
    "subnodos": [
      {
        "titulo": "Definiciones Básicas",
        "descripcion": "Conceptos fundamentales",
        "conceptos": ["Límites", "Continuidad", "Derivada"]
      },
      {
        "titulo": "Reglas de Derivación",
        "descripcion": "Fórmulas y reglas",
        "conceptos": ["Regla de la potencia", "Regla del producto"]
      }
    ]
  },
  "total_apuntes": 3
}
```

**Características:**
- ✅ 1 nodo principal
- ✅ 4-8 subnodos
- ✅ Conceptos clave por subnodo
- ✅ Descripción breve de cada sección

---

## 🏗️ Arquitectura Implementada

### 1. Servicio de IA (`utils/ai_service.py`)

Clase `AIService` con 3 métodos principales:

```python
class AIService:
    def generar_resumen(titulo, contenido) -> str
    def generar_fichas_estudio(titulo, contenido) -> list
    def generar_mapa_mental(titulo, descripcion, apuntes) -> dict
```

**Características:**
- ✅ Manejo de errores robusto
- ✅ Prompts optimizados para educación
- ✅ Response format JSON para fichas y mapas
- ✅ Temperature 0.7 para balance creatividad/precisión
- ✅ Instancia global `ai_service` reutilizable

### 2. Integración en Views

**ApunteViewSet (`apuntes/views.py`):**
- `@action(detail=True, methods=['post']) resumen()`
- `@action(detail=True, methods=['post']) fichas()`

**TemaViewSet (`temas/views.py`):**
- `@action(detail=True, methods=['get'], url_path='mapa-mental') mapa_mental()`

**Validaciones:**
- ✅ Verificación de OPENAI_API_KEY configurada
- ✅ Error 503 si IA no está disponible
- ✅ Error 500 con mensaje descriptivo si falla
- ✅ Permisos IsAuthenticated

### 3. Configuración (`config/settings.py`)

```python
OPENAI_API_KEY = config('OPENAI_API_KEY', default='')
OPENAI_MODEL = config('OPENAI_MODEL', default='gpt-4o-mini')
```

---

## 💰 Costos y Modelos

### Modelos Recomendados

| Modelo | Costo Input | Costo Output | Velocidad | Calidad |
|--------|-------------|--------------|-----------|---------|
| `gpt-4o-mini` | $0.15/M tokens | $0.60/M tokens | ⚡⚡⚡ | ⭐⭐⭐ |
| `gpt-4o` | $2.50/M tokens | $10.00/M tokens | ⚡⚡ | ⭐⭐⭐⭐⭐ |
| `gpt-3.5-turbo` | $0.50/M tokens | $1.50/M tokens | ⚡⚡⚡ | ⭐⭐ |

**Recomendación:** `gpt-4o-mini` es perfecto para estas tareas. Costo bajo y calidad alta.

### Costos Estimados por Operación

| Funcionalidad | Tokens (aprox) | Costo (USD) |
|---------------|----------------|-------------|
| Resumen | 500-1000 | $0.001 |
| Fichas de Estudio | 800-1500 | $0.002 |
| Mapa Mental | 1000-2000 | $0.003 |

**Ejemplo:**
- 100 resúmenes = ~$0.10 USD
- 100 fichas = ~$0.20 USD
- 100 mapas mentales = ~$0.30 USD

---

## 🧪 Pruebas

### Script de Prueba

Ejecutar `test_ai.sh`:

```bash
./test_ai.sh
```

**Requisitos para probar:**
1. ✅ OPENAI_API_KEY configurada en `.env`
2. ✅ Token de autenticación válido
3. ✅ Al menos 1 apunte y 1 tema creados
4. ✅ Créditos en cuenta de OpenAI

### Prueba Manual

```bash
# 1. Registrarse y obtener token
TOKEN=$(curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"jose","password":"password123"}' \
  -s | python3 -c "import sys, json; print(json.load(sys.stdin)['access'])")

# 2. Crear apunte
curl -X POST http://localhost:8000/api/apuntes/ \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Fórmulas de derivadas",
    "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x",
    "tema": 1
  }'

# 3. Probar resumen
curl -X POST http://localhost:8000/api/apuntes/1/resumen/ \
  -H "Authorization: Bearer $TOKEN"

# 4. Probar fichas
curl -X POST http://localhost:8000/api/apuntes/1/fichas/ \
  -H "Authorization: Bearer $TOKEN"

# 5. Probar mapa mental
curl -X GET http://localhost:8000/api/temas/1/mapa-mental/ \
  -H "Authorization: Bearer $TOKEN"
```

---

## 🔧 Manejo de Errores

### Error 503 - Servicio No Disponible
```json
{
  "error": "La funcionalidad de IA no está configurada. Agrega OPENAI_API_KEY al archivo .env"
}
```

**Solución:** Agregar `OPENAI_API_KEY` en `.env`

### Error 500 - Error de IA
```json
{
  "error": "Error al generar resumen: Invalid API key"
}
```

**Causas comunes:**
- API key inválida
- Sin créditos en OpenAI
- Límite de rate alcanzado
- Problema de red

### Error 404 - No Encontrado
```json
{
  "detail": "No encontrado."
}
```

**Solución:** Verificar que el apunte/tema existe y pertenece al usuario

---

## 🎨 Personalización

### Cambiar el Modelo

En `.env`:
```properties
# Más económico
OPENAI_MODEL=gpt-4o-mini

# Más potente
OPENAI_MODEL=gpt-4o

# Más rápido pero menos preciso
OPENAI_MODEL=gpt-3.5-turbo
```

### Modificar Prompts

Editar `utils/ai_service.py`:

```python
def generar_resumen(self, titulo: str, contenido: str) -> str:
    system_prompt = """Tu prompt personalizado aquí"""
    user_prompt = f"""Instrucciones específicas..."""
    return self._call_api(system_prompt, user_prompt)
```

### Usar Otro Proveedor de IA

Para usar **Anthropic Claude**, **Google Gemini**, u otro:

1. Instalar SDK correspondiente
2. Modificar `utils/ai_service.py` para usar la nueva API
3. Actualizar configuración en `settings.py`

Ejemplo para Claude:
```python
from anthropic import Anthropic

class AIService:
    def __init__(self):
        self.client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)
```

---

## 📊 Monitoreo

### Ver Uso de la API

Dashboard de OpenAI: https://platform.openai.com/usage

### Logs

Los errores se registran en la consola del servidor:
```bash
python manage.py runserver
# Ver logs en tiempo real
```

---

## 🚀 Próximas Mejoras

Ideas para extender las funcionalidades:

1. **Caché de resultados** - Guardar resúmenes/fichas en BD para no regenerar
2. **Generación en lote** - Procesar múltiples apuntes a la vez
3. **Personalización por usuario** - Ajustar nivel de detalle según preferencias
4. **Traducción** - Generar contenido en múltiples idiomas
5. **Análisis de dificultad** - Evaluar complejidad del contenido
6. **Quiz interactivo** - Generar exámenes de práctica
7. **Explicación simplificada** - Versión ELI5 de conceptos complejos
8. **Relaciones entre temas** - Sugerir conexiones entre materias

---

## 📝 Documentación Relacionada

- [API_DOCS.md](./API_DOCS.md) - Documentación completa de endpoints
- [README.md](./README.md) - Configuración general del proyecto
- [OpenAI API Reference](https://platform.openai.com/docs/api-reference)
- [OpenAI Best Practices](https://platform.openai.com/docs/guides/prompt-engineering)

---

## ✅ Checklist de Implementación

- [x] Instalar dependencias (openai 2.15.0)
- [x] Crear servicio de IA reutilizable (`utils/ai_service.py`)
- [x] Implementar endpoint de resumen (`POST /api/apuntes/{id}/resumen/`)
- [x] Implementar endpoint de fichas (`POST /api/apuntes/{id}/fichas/`)
- [x] Implementar endpoint de mapa mental (`GET /api/temas/{id}/mapa-mental/`)
- [x] Agregar configuración en `settings.py`
- [x] Actualizar `.env` con variables de IA
- [x] Documentar en `API_DOCS.md`
- [x] Actualizar `README.md`
- [x] Crear script de prueba `test_ai.sh`
- [x] Actualizar `requirements.txt`
- [x] Crear documentación técnica (este archivo)

---

**Fecha de implementación:** 15 de enero de 2026  
**Estado:** ✅ COMPLETO Y FUNCIONAL  
**Versión:** 1.0.0
