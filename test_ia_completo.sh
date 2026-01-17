#!/bin/bash

# Script para probar todas las funcionalidades de IA

echo "🤖 Test de Funcionalidades IA - MindSpace"
echo "=========================================="
echo ""

# Configuración
API_URL="http://localhost:8000/api"
TOKEN="tu-token-aqui"  # ⚠️ REEMPLAZA CON TU TOKEN

# Colores
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 1. Test: Resumen Automático
echo -e "${BLUE}📝 Test 1: Generar Resumen Automático${NC}"
echo "Endpoint: POST /api/apuntes/1/resumen/"
echo ""

curl -X POST "${API_URL}/apuntes/1/resumen/" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  | python3 -m json.tool

echo ""
echo "---"
echo ""

# 2. Test: Fichas de Estudio
echo -e "${BLUE}📚 Test 2: Generar Fichas de Estudio${NC}"
echo "Endpoint: POST /api/apuntes/1/fichas/"
echo ""

curl -X POST "${API_URL}/apuntes/1/fichas/" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  | python3 -m json.tool

echo ""
echo "---"
echo ""

# 3. Test: Mapa Mental
echo -e "${BLUE}🧠 Test 3: Generar Mapa Mental${NC}"
echo "Endpoint: GET /api/temas/1/mapa-mental/"
echo ""

curl -X GET "${API_URL}/temas/1/mapa-mental/" \
  -H "Authorization: Bearer ${TOKEN}" \
  -H "Content-Type: application/json" \
  | python3 -m json.tool

echo ""
echo "---"
echo ""
echo -e "${GREEN}✅ Tests completados${NC}"
