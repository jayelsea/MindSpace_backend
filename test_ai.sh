#!/bin/bash

 # Script de prueba para funcionalidades de IA
# Asegúrate de tener un token de acceso válido y DEEPSEEK_API_KEY configurada

BASE_URL="http://localhost:8000/api"

# Coloca aquí tu token de acceso
TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0b2tlbl90eXBlIjoiYWNjZXNzIiwiZXhwIjoxNzcwNTg1OTE5LCJpYXQiOjE3NzA1ODIzMTksImp0aSI6ImE2NzQyYmFmMThhYzQ4NWY4NmZiYWM4ZjJhM2YxOTBiIiwidXNlcl9pZCI6IjQifQ.SXzax7Q3Pjh4u7-3qHp6CZAmId8ErZD2edwIG7B3qa0"

echo "======================================"
echo "TESTING AI ENDPOINTS"
echo "======================================"
echo ""
echo "⚠️  NOTA: Estas pruebas requieren:"
echo "   1. DEEPSEEK_API_KEY configurada en .env"
echo "   2. Créditos en tu cuenta de DeepSeek"
echo "   3. Un apunte y tema existentes"
echo ""
echo "--------------------------------------"

# 1. Generar resumen de un apunte
echo "1️⃣  Generar resumen automático"
echo "Generando resumen del apunte ID 1..."
curl -X POST "$BASE_URL/apuntes/1/resumen/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 2. Generar fichas de estudio
echo "2️⃣  Generar fichas de estudio"
echo "Generando fichas del apunte ID 1..."
curl -X POST "$BASE_URL/apuntes/1/fichas/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

# 3. Generar mapa mental
echo "3️⃣  Generar mapa mental"
echo "Generando mapa mental del tema ID 1..."
curl -X GET "$BASE_URL/temas/1/mapa-mental/" \
  -H "Authorization: Bearer $TOKEN" \
  -s | python3 -m json.tool
echo ""
echo "--------------------------------------"

echo "======================================"
echo "TESTING COMPLETO ✅"
echo "======================================"
echo ""
echo "💡 TIPS:"
echo "   - Si recibes error 503: configura DEEPSEEK_API_KEY en .env"
echo "   - Si recibes error 401: actualiza el TOKEN en este script"
echo "   - Si recibes error 404: verifica que existan apuntes/temas"
echo "   - Cada llamada a la API de DeepSeek tiene un costo (ver documentación oficial)"
