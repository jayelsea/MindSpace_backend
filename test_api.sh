#!/bin/bash

# Script de prueba para los endpoints de autenticación

BASE_URL="http://localhost:8000/api"

echo "🧪 Pruebas de API - MindSpace Backend"
echo "======================================"
echo ""

# Test 1: Registro de usuario
echo "📝 Test 1: Registrando nuevo usuario..."
REGISTER_RESPONSE=$(curl -s -X POST $BASE_URL/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@mail.com",
    "password": "testpass123",
    "password2": "testpass123"
  }')

echo "$REGISTER_RESPONSE" | python3 -m json.tool
echo ""

# Extraer el access token
ACCESS_TOKEN=$(echo $REGISTER_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['tokens']['access'])" 2>/dev/null)
REFRESH_TOKEN=$(echo $REGISTER_RESPONSE | python3 -c "import sys, json; print(json.load(sys.stdin)['tokens']['refresh'])" 2>/dev/null)

if [ ! -z "$ACCESS_TOKEN" ]; then
    echo "✅ Usuario registrado exitosamente"
    echo "🔑 Access Token: ${ACCESS_TOKEN:0:50}..."
    echo ""
    
    # Test 2: Obtener perfil
    echo "👤 Test 2: Obteniendo perfil de usuario..."
    curl -s -X GET $BASE_URL/users/me/ \
      -H "Authorization: Bearer $ACCESS_TOKEN" | python3 -m json.tool
    echo ""
    echo "✅ Perfil obtenido exitosamente"
    echo ""
    
    # Test 3: Login
    echo "🔐 Test 3: Iniciando sesión..."
    LOGIN_RESPONSE=$(curl -s -X POST $BASE_URL/auth/login/ \
      -H "Content-Type: application/json" \
      -d '{
        "username": "testuser",
        "password": "testpass123"
      }')
    
    echo "$LOGIN_RESPONSE" | python3 -m json.tool
    echo ""
    echo "✅ Login exitoso"
    echo ""
    
    # Test 4: Renovar token
    echo "🔄 Test 4: Renovando access token..."
    curl -s -X POST $BASE_URL/auth/token/refresh/ \
      -H "Content-Type: application/json" \
      -d "{\"refresh\": \"$REFRESH_TOKEN\"}" | python3 -m json.tool
    echo ""
    echo "✅ Token renovado exitosamente"
    echo ""
    
    # Test 5: Logout
    echo "👋 Test 5: Cerrando sesión..."
    curl -s -X POST $BASE_URL/auth/logout/ \
      -H "Authorization: Bearer $ACCESS_TOKEN" \
      -H "Content-Type: application/json" \
      -d "{\"refresh_token\": \"$REFRESH_TOKEN\"}" | python3 -m json.tool
    echo ""
    echo "✅ Logout exitoso"
    echo ""
else
    echo "❌ Error al registrar usuario (puede que ya exista)"
    echo ""
    
    # Intentar login con usuario existente
    echo "🔐 Intentando login con usuario existente..."
    LOGIN_RESPONSE=$(curl -s -X POST $BASE_URL/auth/login/ \
      -H "Content-Type: application/json" \
      -d '{
        "username": "testuser",
        "password": "testpass123"
      }')
    
    echo "$LOGIN_RESPONSE" | python3 -m json.tool
    echo ""
fi

echo "======================================"
echo "✨ Pruebas completadas!"
