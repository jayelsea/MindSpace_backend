#!/bin/bash

# Script de prueba para los endpoints de Materias

BASE_URL="http://localhost:8000/api"

echo "🧪 Pruebas de API - Materias (MindSpace)"
echo "=========================================="
echo ""

# Primero hacer login para obtener token
echo "🔐 Obteniendo token de autenticación..."
LOGIN_RESPONSE=$(curl -s -X POST $BASE_URL/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "password": "testpass123"
  }')

ACCESS_TOKEN=$(echo $LOGIN_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['tokens']['access'])" 2>/dev/null)

if [ -z "$ACCESS_TOKEN" ]; then
    echo "❌ Error: No se pudo obtener el token de acceso"
    echo "Asegúrate de que el usuario 'testuser' exista"
    exit 1
fi

echo "✅ Token obtenido: ${ACCESS_TOKEN:0:30}..."
echo ""

# Test 1: Crear primera materia
echo "📝 Test 1: Creando primera materia (Cálculo)..."
MATERIA1=$(curl -s -X POST $BASE_URL/materias/ \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Cálculo Diferencial",
    "codigo": "MAT101",
    "descripcion": "Introducción al cálculo diferencial",
    "profesor": "Dr. Juan Pérez",
    "creditos": 4,
    "semestre": "2024-1",
    "color": "#3B82F6"
  }')

echo "$MATERIA1" | python3 -m json.tool
MATERIA1_ID=$(echo $MATERIA1 | python3 -c "import sys, json; print(json.load(sys.stdin)['materia']['id'])" 2>/dev/null)
echo ""

# Test 2: Crear segunda materia
echo "📝 Test 2: Creando segunda materia (Programación)..."
MATERIA2=$(curl -s -X POST $BASE_URL/materias/ \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Programación Web",
    "codigo": "INF202",
    "descripcion": "Desarrollo de aplicaciones web con Django",
    "profesor": "Ing. María González",
    "creditos": 3,
    "semestre": "2024-1",
    "color": "#10B981"
  }')

echo "$MATERIA2" | python3 -m json.tool
MATERIA2_ID=$(echo $MATERIA2 | python3 -c "import sys, json; print(json.load(sys.stdin)['materia']['id'])" 2>/dev/null)
echo ""

# Test 3: Crear tercera materia
echo "📝 Test 3: Creando tercera materia (Base de Datos)..."
curl -s -X POST $BASE_URL/materias/ \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "nombre": "Base de Datos",
    "codigo": "INF301",
    "profesor": "Dr. Carlos Mendoza",
    "creditos": 4,
    "semestre": "2024-2",
    "color": "#F59E0B"
  }' | python3 -m json.tool
echo ""

# Test 4: Listar todas las materias
echo "📚 Test 4: Listando todas las materias..."
curl -s -X GET $BASE_URL/materias/ \
  -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
echo ""

# Test 5: Obtener una materia específica
if [ ! -z "$MATERIA1_ID" ]; then
    echo "📖 Test 5: Obteniendo materia específica (ID: $MATERIA1_ID)..."
    curl -s -X GET $BASE_URL/materias/$MATERIA1_ID/ \
      -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
    echo ""
fi

# Test 6: Actualizar materia (PATCH)
if [ ! -z "$MATERIA1_ID" ]; then
    echo "✏️  Test 6: Actualizando materia parcialmente..."
    curl -s -X PATCH $BASE_URL/materias/$MATERIA1_ID/ \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      -H "Content-Type: application/json" \
      -d '{
        "profesor": "Dr. Pedro Ramírez",
        "creditos": 5,
        "color": "#8B5CF6"
      }' | python3 -m json.tool
    echo ""
fi

# Test 7: Obtener estadísticas
echo "📊 Test 7: Obteniendo estadísticas..."
curl -s -X GET $BASE_URL/materias/estadisticas/ \
  -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
echo ""

# Test 8: Filtrar materias activas
echo "🔍 Test 8: Filtrando solo materias activas..."
curl -s -X GET "$BASE_URL/materias/?activo=true" \
  -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
echo ""

# Test 9: Eliminar materia (soft delete)
if [ ! -z "$MATERIA2_ID" ]; then
    echo "🗑️  Test 9: Eliminando materia (soft delete)..."
    curl -s -X DELETE $BASE_URL/materias/$MATERIA2_ID/ \
      -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
    echo ""
fi

# Test 10: Verificar que la materia está inactiva
echo "🔍 Test 10: Listando materias (verificar eliminación)..."
curl -s -X GET $BASE_URL/materias/ \
  -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
echo ""

# Test 11: Restaurar materia
if [ ! -z "$MATERIA2_ID" ]; then
    echo "♻️  Test 11: Restaurando materia eliminada..."
    curl -s -X POST $BASE_URL/materias/$MATERIA2_ID/restaurar/ \
      -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
    echo ""
fi

echo "=========================================="
echo "✨ Pruebas de Materias completadas!"
echo ""
echo "💡 Tip: Puedes ver todas tus materias en:"
echo "   http://localhost:8000/api/materias/"
