# 🎯 Guide d'Installation et d'Utilisation sur PyCharm

## 📦 Étape 1 : Ouvrir le projet dans PyCharm

1. Lancez **PyCharm**
2. Cliquez sur **File > Open**
3. Naviguez vers le dossier `local_chat_app` et sélectionnez-le
4. Cliquez sur **OK**

PyCharm va ouvrir le projet et indexer les fichiers.

## 🐍 Étape 2 : Configurer l'interpréteur Python

### Option A : PyCharm détecte automatiquement le venv

Si PyCharm détecte le venv automatiquement, vous verrez en bas à droite :
- `Python 3.x (local_chat_app)` ou similaire
- Sinon, passez à l'Option B

### Option B : Configuration manuelle

1. Cliquez sur **File > Settings** (ou `Ctrl+Alt+S` sur Windows/Linux, `Cmd+,` sur Mac)
2. Allez dans **Project: local_chat_app > Python Interpreter**
3. Cliquez sur l'icône d'engrenage ⚙️ puis **Add...**
4. Sélectionnez **Existing environment**
5. Cliquez sur les trois points `...` et naviguez vers :
   - **Linux/Mac** : `local_chat_app/venv/bin/python`
   - **Windows** : `local_chat_app\venv\Scripts\python.exe`
6. Cliquez sur **OK** puis **Apply**

## 📚 Étape 3 : Installer les dépendances

### Méthode 1 : Via le Terminal PyCharm (Recommandé)

1. Ouvrez le Terminal dans PyCharm (en bas de l'écran) ou `Alt+F12`
2. L'environnement virtuel devrait s'activer automatiquement (vous verrez `(venv)` au début de la ligne)
3. Tapez :
   ```bash
   pip install -r requirements.txt
   ```

### Méthode 2 : Via l'interface PyCharm

Si PyCharm affiche une notification "Package requirements" :
1. Cliquez sur **Install requirements**
2. Sélectionnez toutes les dépendances
3. Cliquez sur **Install**

## 🗄️ Étape 4 : Configurer la base de données

Dans le Terminal PyCharm :

```bash
# Créer les migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Créer les utilisateurs de test
python create_test_users.py
```

Vous devriez voir :
```
✅ Utilisateur créé: alice (mot de passe: alice123)
✅ Utilisateur créé: bob (mot de passe: bob123)
✅ Utilisateur créé: charlie (mot de passe: charlie123)
```

## 🚀 Étape 5 : Créer une configuration de lancement

### Configuration automatique

1. Ouvrez `manage.py` dans PyCharm
2. Faites un clic droit dans l'éditeur
3. Sélectionnez **Run 'manage'** ou **Modify Run Configuration...**

### Configuration manuelle (Recommandé)

1. Cliquez sur **Run > Edit Configurations...** (en haut à droite)
2. Cliquez sur le **+** (Add New Configuration)
3. Sélectionnez **Python**
4. Configurez comme suit :
   - **Name** : `Django Server` (ou un nom de votre choix)
   - **Script path** : Cliquez sur le dossier et sélectionnez `manage.py`
   - **Parameters** : `runserver 0.0.0.0:8000`
   - **Python interpreter** : Devrait être `Python 3.x (local_chat_app)` automatiquement
   - **Working directory** : Devrait être le dossier `local_chat_app` automatiquement
   - **Environment variables** : (laisser vide)
   
5. Cliquez sur **Apply** puis **OK**

## ▶️ Étape 6 : Lancer le serveur

### Option 1 : Via la configuration (Recommandé)

1. En haut à droite, sélectionnez votre configuration **Django Server**
2. Cliquez sur le bouton ▶️ (Play/Run) vert
3. Le serveur démarre dans la console PyCharm

### Option 2 : Via le Terminal

Dans le Terminal PyCharm :
```bash
python manage.py runserver 0.0.0.0:8000
```

### Option 3 : Via les scripts

**Linux/Mac** :
```bash
./start.sh
```

**Windows** :
```cmd
start.bat
```

## 🌐 Étape 7 : Accéder à l'application

Une fois le serveur démarré, vous verrez :
```
Starting development server at http://0.0.0.0:8000/
```

Ouvrez votre navigateur et allez à :
- **Local** : http://127.0.0.1:8000
- **Sur le réseau** : http://[VOTRE_IP]:8000

### Trouver votre IP locale

**Windows** :
- Dans le Terminal : `ipconfig`
- Cherchez "Adresse IPv4" (ex: 192.168.1.100)

**Linux/Mac** :
- Dans le Terminal : `hostname -I` ou `ifconfig`
- Cherchez l'adresse inet (ex: 192.168.1.100)

## 🧪 Étape 8 : Tester l'application

### Test avec plusieurs utilisateurs

1. **Navigateur 1** : Connectez-vous avec `alice` / `alice123`
2. **Navigateur 2** (fenêtre privée ou autre navigateur) : Connectez-vous avec `bob` / `bob123`

### Test des fonctionnalités

1. **Messages texte** :
   - Alice crée une conversation privée avec Bob
   - Envoyez des messages dans les deux sens

2. **Partage de fichiers** :
   - Cliquez sur 📎 pour envoyer un fichier
   - Cliquez sur 🖼️ pour envoyer une image

3. **Messages vocaux** :
   - Cliquez sur 🎤 pour enregistrer
   - Parlez puis cliquez à nouveau pour envoyer
   - Autorisez l'accès au micro si demandé

4. **Appels vidéo/audio** :
   - Cliquez sur 📹 ou 📞
   - Autorisez l'accès caméra/micro
   - L'autre utilisateur doit accepter l'appel

## 🔧 Dépannage PyCharm

### Le venv n'est pas détecté

1. Supprimez le dossier `.idea` dans `local_chat_app`
2. Fermez et rouvrez le projet dans PyCharm
3. Refaites la configuration de l'interpréteur (Étape 2)

### Erreur "No module named 'django'"

Les packages ne sont pas installés dans le bon environnement :
1. Ouvrez le Terminal PyCharm
2. Vérifiez que `(venv)` apparaît au début de la ligne
3. Si non, tapez :
   - Linux/Mac : `source venv/bin/activate`
   - Windows : `venv\Scripts\activate`
4. Réinstallez : `pip install -r requirements.txt`

### Le serveur ne démarre pas

**Port déjà utilisé** :
```bash
# Utilisez un autre port
python manage.py runserver 0.0.0.0:8001
```

**Erreur de migration** :
```bash
python manage.py migrate
```

### Les WebSockets ne fonctionnent pas

1. Vérifiez que `channels` est installé :
   ```bash
   pip list | grep channels
   ```
2. Vérifiez la console du navigateur (F12) pour les erreurs
3. Relancez le serveur

### Les appels vidéo ne marchent pas

1. **Vérifiez le navigateur** : Utilisez Chrome ou Firefox
2. **HTTPS requis** : Pour les appels sur réseau, vous pourriez avoir besoin de HTTPS
3. **Autorisations** : Vérifiez que le navigateur a accès caméra/micro
4. **Pare-feu** : Assurez-vous que le port 8000 n'est pas bloqué

## 💡 Astuces PyCharm

### Déboguer l'application

1. Placez des breakpoints dans le code (clic sur la marge gauche)
2. Lancez en mode Debug (🐛 au lieu de ▶️)
3. L'exécution s'arrêtera aux breakpoints

### Utiliser le debugger Django

PyCharm Professional a un support intégré pour Django :
1. **Run > Edit Configurations...**
2. Changez le type en **Django Server** (au lieu de Python)
3. Configurez le port et les paramètres

### Console Python Django

Dans PyCharm :
1. **Tools > Run manage.py Task...**
2. Tapez `shell` pour ouvrir le shell Django
3. Vous pouvez tester des requêtes :
   ```python
   from chat.models import Room, Message
   rooms = Room.objects.all()
   ```

### Base de données

1. Ouvrez la vue **Database** (à droite)
2. Cliquez sur **+** > **Data Source** > **SQLite**
3. Sélectionnez `db.sqlite3`
4. Vous pouvez maintenant explorer la base de données visuellement

## 📊 Structure des fichiers importants

```
local_chat_app/
├── manage.py              ← Script principal Django
├── requirements.txt       ← Dépendances Python
├── start.sh / start.bat   ← Scripts de lancement rapide
├── create_test_users.py   ← Création d'utilisateurs
├── chat_system/           ← Configuration du projet
│   ├── settings.py        ← Paramètres (DB, apps, etc.)
│   ├── urls.py            ← URLs principales
│   └── asgi.py            ← Configuration WebSocket
└── chat/                  ← Application principale
    ├── models.py          ← Modèles de données
    ├── views.py           ← Logique des vues
    ├── consumers.py       ← Logique WebSocket
    ├── urls.py            ← URLs de l'app
    └── templates/         ← Templates HTML
```

## 🎓 Ressources pour apprendre

- **Django** : https://docs.djangoproject.com/
- **Django Channels** : https://channels.readthedocs.io/
- **WebRTC** : https://webrtc.org/
- **WebSocket** : https://developer.mozilla.org/en-US/docs/Web/API/WebSocket

## ✅ Checklist finale

- [ ] Projet ouvert dans PyCharm
- [ ] Interpréteur Python configuré (venv)
- [ ] Dépendances installées (`pip install -r requirements.txt`)
- [ ] Migrations appliquées (`python manage.py migrate`)
- [ ] Utilisateurs test créés (`python create_test_users.py`)
- [ ] Configuration de lancement créée
- [ ] Serveur démarre sans erreur
- [ ] Application accessible dans le navigateur
- [ ] Test de connexion réussi

---

**Vous êtes prêt ! Bon développement ! 🚀💬**
