#!/bin/bash

# Script de prueba para endpoints de Apuntes
# Asegúrate de tener un token de acceso válido

BASE_URL="http://localhost:8000/api"

# Coloca aquí tu token de acceso
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."

echo "======================================"
echo "TESTING APUNTES ENDPOINTS"
echo "======================================"
echo ""

# 1. Listar todos los apuntes
echo "1️⃣  Listar todos los apuntes"
curl -X GET "$BASE_URL/apuntes/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 2. Crear un apunte
echo "2️⃣  Crear un apunte nuevo"
curl -X POST "$BASE_URL/apuntes/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "titulo": "Fórmulas de derivadas básicas",
    "contenido": "d/dx(x^n) = nx^(n-1)\nd/dx(e^x) = e^x\nd/dx(ln x) = 1/x",
    "tema": 1,
    "etiquetas": "matemáticas,cálculo,derivadas,fórmulas",
    "prioridad": "alta",
    "es_favorito": true,
    "archivo_url": "https://drive.google.com/file/d/abc123"
  }' \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 3. Obtener un apunte específico
echo "3️⃣  Obtener apunte con ID 1"
curl -X GET "$BASE_URL/apuntes/1/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 4. Actualizar apunte (PATCH)
echo "4️⃣  Actualizar prioridad de apunte"
curl -X PATCH "$BASE_URL/apuntes/1/" \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "prioridad": "media"
  }' \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 5. Marcar como favorito
echo "5️⃣  Marcar apunte como favorito"
curl -X POST "$BASE_URL/apuntes/1/marcar_favorito/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 6. Listar apuntes de un tema
echo "6️⃣  Listar apuntes del tema 1"
curl -X GET "$BASE_URL/apuntes/?tema_id=1" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 7. Filtrar por prioridad
echo "7️⃣  Filtrar apuntes de prioridad alta"
curl -X GET "$BASE_URL/apuntes/?prioridad=alta" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 8. Buscar en apuntes
echo "8️⃣  Buscar apuntes con texto 'derivadas'"
curl -X GET "$BASE_URL/apuntes/?search=derivadas" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 9. Obtener favoritos
echo "9️⃣  Obtener todos los apuntes favoritos"
curl -X GET "$BASE_URL/apuntes/favoritos/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 10. Apuntes por prioridad
echo "🔟 Obtener apuntes agrupados por prioridad"
curl -X GET "$BASE_URL/apuntes/por_prioridad/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 11. Estadísticas de apuntes
echo "1️⃣1️⃣  Obtener estadísticas de apuntes"
curl -X GET "$BASE_URL/apuntes/estadisticas/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 12. Desmarcar favorito
echo "1️⃣2️⃣  Desmarcar apunte como favorito"
curl -X POST "$BASE_URL/apuntes/1/desmarcar_favorito/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 13. Eliminar apunte (soft delete)
echo "1️⃣3️⃣  Eliminar apunte (soft delete)"
curl -X DELETE "$BASE_URL/apuntes/1/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 14. Restaurar apunte
echo "1️⃣4️⃣  Restaurar apunte eliminado"
curl -X POST "$BASE_URL/apuntes/1/restaurar/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

echo "======================================"
echo "TESTING COMPLETO ✅"
echo "======================================"
