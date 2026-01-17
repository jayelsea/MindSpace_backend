#!/bin/bash

# Script para probar INDIVIDUALMENTE cada funcionalidad

API_URL="http://localhost:8000/api"
TOKEN="tu-token-aqui"  # ⚠️ REEMPLAZA CON TU TOKEN

echo "Selecciona la funcionalidad a probar:"
echo ""
echo "1) 📝 Resumen Automático"
echo "2) 📚 Fichas de Estudio"
echo "3) 🧠 Mapa Mental"
echo ""
read -p "Opción (1-3): " opcion

case $opcion in
  1)
    echo ""
    echo "📝 Generando resumen..."
    curl -X POST "${API_URL}/apuntes/1/resumen/" \
      -H "Authorization: Bearer ${TOKEN}" \
      -H "Content-Type: application/json" \
      | python3 -m json.tool
    ;;
  2)
    echo ""
    echo "📚 Generando fichas de estudio..."
    curl -X POST "${API_URL}/apuntes/1/fichas/" \
      -H "Authorization: Bearer ${TOKEN}" \
      -H "Content-Type: application/json" \
      | python3 -m json.tool
    ;;
  3)
    echo ""
    echo "🧠 Generando mapa mental..."
    curl -X GET "${API_URL}/temas/1/mapa-mental/" \
      -H "Authorization: Bearer ${TOKEN}" \
      -H "Content-Type: application/json" \
      | python3 -m json.tool
    ;;
  *)
    echo "Opción inválida"
    exit 1
    ;;
esac
