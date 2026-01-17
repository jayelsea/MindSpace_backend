# 🚀 Guía de Inicio Rápido - Funcionalidades de IA

## ⚡ Configuración en 5 Minutos

### Paso 1: Obtener API Key de OpenAI

1. **Crear cuenta** (si no tienes):
   - Ir a https://platform.openai.com/signup
   - Registrarte con email
   - Verificar email

2. **Generar API Key**:
   - Iniciar sesión en https://platform.openai.com/
   - Ir a API Keys: https://platform.openai.com/api-keys
   - Click en "Create new secret key"
   - Copiar la key (empieza con `sk-proj-...`)
   - ⚠️ **Importante:** Guarda la key, no la podrás ver de nuevo

3. **Agregar créditos**:
   - Ir a Billing: https://platform.openai.com/settings/organization/billing
   - Click "Add payment method"
   - Agregar tarjeta
   - Comprar créditos: $5 USD es suficiente para empezar

---

### Paso 2: Configurar en tu Proyecto

1. **Abrir archivo `.env`**:
```bash
nano .env
```

2. **Agregar configuración**:
```properties
# Al final del archivo, agregar:
OPENAI_API_KEY=sk-proj-TU-API-KEY-AQUI
OPENAI_MODEL=gpt-4o-mini
```

3. **Guardar y cerrar** (Ctrl+O, Enter, Ctrl+X)

---

### Paso 3: Verificar que Funciona

```bash
# Reiniciar servidor
python manage.py runserver
```

En otra terminal:

```bash
# Probar que no hay errores
python manage.py check
```

Debería mostrar: `System check identified no issues (0 silenced).`

---

### Paso 4: Probar los Endpoints

#### A. Obtener Token de Autenticación

```bash
curl -X POST http://localhost:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "tu_usuario",
    "password": "tu_contraseña"
  }'
```

Copiar el `access` token de la respuesta.

#### B. Probar Resumen

```bash
curl -X POST http://localhost:8000/api/apuntes/1/resumen/ \
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

**Respuesta esperada:**
```json
{
  "resumen": "Texto resumido del apunte...",
  "apunte_id": 1,
  "apunte_titulo": "..."
}
```

#### C. Probar Fichas

```bash
curl -X POST http://localhost:8000/api/apuntes/1/fichas/ \
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

**Respuesta esperada:**
```json
{
  "fichas": [
    {"pregunta": "...", "respuesta": "..."}
  ],
  "total_fichas": 5
}
```

#### D. Probar Mapa Mental

```bash
curl -X GET http://localhost:8000/api/temas/1/mapa-mental/ \
  -H "Authorization: Bearer TU_TOKEN_AQUI"
```

**Respuesta esperada:**
```json
{
  "mapa_mental": {
    "nodo_principal": "...",
    "subnodos": [...]
  }
}
```

---

### Paso 5: Usar el Script de Prueba

```bash
# 1. Editar script
nano test_ai.sh

# 2. Reemplazar TOKEN con tu token real
TOKEN="eyJ..."

# 3. Guardar y ejecutar
./test_ai.sh
```

---

## 🔧 Solución de Problemas

### ❌ Error: "La funcionalidad de IA no está configurada"

**Causa:** `OPENAI_API_KEY` no está en `.env`

**Solución:**
```bash
# Verificar que existe
grep OPENAI_API_KEY .env

# Si no existe, agregarlo
echo "OPENAI_API_KEY=tu-key-aqui" >> .env

# Reiniciar servidor
python manage.py runserver
```

---

### ❌ Error: "Invalid API key"

**Causa:** La API key es incorrecta o inválida

**Solución:**
1. Verificar que copiaste la key completa
2. Verificar que no tiene espacios extra
3. Generar una nueva key en OpenAI

---

### ❌ Error: "You exceeded your current quota"

**Causa:** No tienes créditos en tu cuenta de OpenAI

**Solución:**
1. Ir a https://platform.openai.com/settings/organization/billing
2. Agregar método de pago
3. Comprar créditos

---

### ❌ Error 404: "No encontrado"

**Causa:** El apunte/tema no existe o no pertenece al usuario

**Solución:**
```bash
# Listar apuntes disponibles
curl -X GET http://localhost:8000/api/apuntes/ \
  -H "Authorization: Bearer TU_TOKEN"

# Usar el ID de un apunte que sí existe
```

---

### ❌ Rate Limit

**Causa:** Demasiadas requests a OpenAI API

**Solución:**
- Esperar 1 minuto
- Reducir frecuencia de llamadas
- Considerar implementar caché

---

## 📊 Monitorear Uso

### Ver consumo en OpenAI:

https://platform.openai.com/usage

Aquí puedes ver:
- Requests realizados
- Tokens consumidos
- Costo total
- Límites actuales

---

## 💡 Tips de Uso

### 1. Empezar con Contenido Pequeño
- Primeros apuntes: 100-200 palabras
- Verificar que funciona bien
- Luego probar con contenido más largo

### 2. Optimizar Costos
- Usar `gpt-4o-mini` (es más barato)
- Generar resúmenes solo cuando sea necesario
- Implementar caché para evitar regenerar

### 3. Mejorar Resultados
- Escribir apuntes claros y estructurados
- Usar títulos descriptivos
- Incluir conceptos clave en el contenido

---

## 🎓 Ejemplos de Uso Real

### Ejemplo 1: Resumen de Fórmulas

**Apunte:**
```
Título: Fórmulas de Derivadas
Contenido: 
d/dx(x^n) = nx^(n-1)
d/dx(e^x) = e^x
d/dx(ln x) = 1/x
d/dx(sin x) = cos x
d/dx(cos x) = -sin x
```

**Resumen generado:**
```
Este apunte cubre las fórmulas fundamentales de derivadas:

• Regla de la potencia: d/dx(x^n) = nx^(n-1)
• Derivada exponencial: d/dx(e^x) = e^x
• Derivada logarítmica: d/dx(ln x) = 1/x
• Derivadas trigonométricas:
  - d/dx(sin x) = cos x
  - d/dx(cos x) = -sin x

Estas son esenciales para el cálculo diferencial.
```

---

### Ejemplo 2: Fichas de Historia

**Apunte:**
```
Título: Segunda Guerra Mundial
Contenido: La Segunda Guerra Mundial (1939-1945) fue un conflicto...
[contenido extenso]
```

**Fichas generadas:**
```json
[
  {
    "pregunta": "¿Cuándo comenzó la Segunda Guerra Mundial?",
    "respuesta": "El 1 de septiembre de 1939"
  },
  {
    "pregunta": "¿Cuáles fueron las principales potencias del Eje?",
    "respuesta": "Alemania, Italia y Japón"
  }
]
```

---

### Ejemplo 3: Mapa Mental de Programación

**Tema:** Programación Orientada a Objetos

**Mapa generado:**
```json
{
  "nodo_principal": "POO",
  "subnodos": [
    {
      "titulo": "Conceptos Básicos",
      "conceptos": ["Clases", "Objetos", "Instancias"]
    },
    {
      "titulo": "Pilares",
      "conceptos": ["Encapsulamiento", "Herencia", "Polimorfismo"]
    }
  ]
}
```

---

## ✅ Checklist de Verificación

Antes de usar en producción:

- [ ] OPENAI_API_KEY configurada en `.env`
- [ ] Créditos agregados en OpenAI
- [ ] Servidor Django funcionando
- [ ] Endpoints probados con curl
- [ ] Test script ejecutado exitosamente
- [ ] Sin errores en logs
- [ ] Respuestas de IA coherentes
- [ ] Tiempos de respuesta aceptables (2-5 seg)

---

## 📞 Soporte

Si tienes problemas:

1. **Revisar logs del servidor:**
   ```bash
   # Ver en tiempo real
   python manage.py runserver
   ```

2. **Verificar configuración:**
   ```bash
   python manage.py check
   ```

3. **Consultar documentación:**
   - `AI_FEATURES.md` - Documentación técnica
   - `API_DOCS.md` - Referencia API
   - OpenAI Docs: https://platform.openai.com/docs

---

**¡Listo! 🎉**

Ahora tienes funcionalidades de IA completamente integradas en tu backend de MindSpace.
