@echo off
echo ========================================
echo   💬 Système de Chat Local - Démarrage
echo ========================================
echo.

REM Activer l'environnement virtuel
call venv\Scripts\activate.bat

echo 🚀 Démarrage du serveur Django...
echo    Accès local : http://127.0.0.1:8000
echo.
echo 📌 Utilisateurs de test :
echo    - alice / alice123
echo    - bob / bob123
echo    - charlie / charlie123
echo.
echo ⏹️  Pour arrêter : Ctrl+C
echo ========================================
echo.

REM Démarrer le serveur
python manage.py runserver 0.0.0.0:8000

pause
