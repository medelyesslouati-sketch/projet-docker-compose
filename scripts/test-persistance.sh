#!/bin/bash
# Test de persistance Compose (T2 + T3)
set -e
PORT=5000

echo "1) Démarrage..."
docker compose up -d --build
sleep 20

echo "2) Ajout d'une tâche..."
curl -s -X POST -d "title=test-persistance" http://localhost:$PORT/add > /dev/null

echo "3) Arrêt (down) puis redémarrage..."
docker compose down
docker compose up -d
sleep 20

echo "4) Vérification..."
if curl -s http://localhost:$PORT/ | grep -q "test-persistance"; then
  echo "✅ PERSISTANCE OK : la tâche est toujours là"
else
  echo "❌ ECHEC : la tâche a disparu"
  exit 1
fi

echo "5) Suppression du volume (T3)..."
docker compose down -v
echo "Terminé : les données ont été supprimées volontairement."