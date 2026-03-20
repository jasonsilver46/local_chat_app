#!/bin/bash

echo "========================================"
echo "  💬 Système de Chat Local - Démarrage"
echo "========================================"
echo ""

# Activer l'environnement virtuel
source venv/bin/activate

# Afficher l'IP locale
echo "🌐 Votre adresse IP locale :"
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    hostname -I | awk '{print "   http://"$1":8000"}'
elif [[ "$OSTYPE" == "darwin"* ]]; then
    ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print "   http://"$2":8000"}'
else
    echo "   Vérifiez votre IP avec 'ipconfig' ou 'ifconfig'"
fi

echo ""
echo "🚀 Démarrage du serveur Django..."
echo "   Accès local : http://127.0.0.1:8000"
echo ""
echo "📌 Utilisateurs de test :"
echo "   - alice / alice123"
echo "   - bob / bob123"
echo "   - charlie / charlie123"
echo ""
echo "⏹️  Pour arrêter : Ctrl+C"
echo "========================================"
echo ""

# Démarrer le serveur
python manage.py runserver 0.0.0.0:8000
