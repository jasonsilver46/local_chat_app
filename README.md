# 💬 Système de Chat Local - Application Type WhatsApp

Application de chat en temps réel développée avec Django et Django Channels, permettant la communication sur un réseau local avec toutes les fonctionnalités d'une application moderne de messagerie.

## ✨ Fonctionnalités

### 📱 Messagerie
- ✅ **Chat en temps réel** avec WebSockets
- ✅ **Messages texte** instantanés
- ✅ **Conversations privées** entre utilisateurs
- ✅ **Salons de groupe** publics ou privés
- ✅ **Indicateur de frappe** en direct
- ✅ **Statut en ligne/hors ligne** des utilisateurs

### 📎 Partage de Fichiers
- ✅ **Images** - Envoi et affichage inline
- ✅ **Documents** - PDF, Word, Excel, etc.
- ✅ **Messages vocaux** - Enregistrement et lecture audio
- ✅ **Téléchargement** de tous les fichiers partagés

### 📞 Appels
- ✅ **Appels audio** peer-to-peer (WebRTC)
- ✅ **Appels vidéo** en temps réel
- ✅ **Contrôles d'appel** - Mute, désactivation vidéo
- ✅ **Notification d'appel** entrant

## 🛠️ Technologies Utilisées

- **Backend**: Django 4.2.7
- **WebSocket**: Django Channels 4.0.0
- **Base de données**: SQLite (local)
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Communication temps réel**: WebRTC + WebSockets
- **Upload de fichiers**: Django FileField avec Pillow

## 📋 Prérequis

- Python 3.8 ou supérieur
- pip (gestionnaire de packages Python)
- Navigateur moderne (Chrome, Firefox, Edge) avec support WebRTC

## 🚀 Installation sur PyCharm

### 1. Cloner/Télécharger le projet

Placez le dossier `local_chat_app` où vous le souhaitez.

### 2. Ouvrir le projet dans PyCharm

1. Ouvrez PyCharm
2. **File > Open** et sélectionnez le dossier `local_chat_app`

### 3. Configurer l'environnement virtuel

PyCharm devrait détecter automatiquement le `venv`. Si ce n'est pas le cas :

1. **File > Settings** (Ctrl+Alt+S)
2. **Project: local_chat_app > Python Interpreter**
3. Cliquez sur l'icône d'engrenage ⚙️ > **Add**
4. Sélectionnez **Existing environment**
5. Naviguez vers : `local_chat_app/venv/bin/python` (Linux/Mac) ou `local_chat_app/venv/Scripts/python.exe` (Windows)

### 4. Installer les dépendances

Dans le Terminal PyCharm :

```bash
# Activer l'environnement virtuel
source venv/bin/activate  # Linux/Mac
# OU
venv\Scripts\activate  # Windows

# Installer les packages
pip install -r requirements.txt
```

### 5. Appliquer les migrations (déjà fait normalement)

```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Créer des utilisateurs de test

```bash
python create_test_users.py
```

Cela créera 3 utilisateurs :
- **alice** / alice123
- **bob** / bob123
- **charlie** / charlie123

## 🎮 Utilisation

### Démarrer le serveur

Dans le Terminal PyCharm :

```bash
python manage.py runserver 0.0.0.0:8000
```

L'application sera accessible à :
- **Localement** : http://127.0.0.1:8000
- **Sur le réseau** : http://[VOTRE_IP]:8000

### Trouver votre IP locale

**Windows** :
```cmd
ipconfig
```
Cherchez "Adresse IPv4"

**Linux/Mac** :
```bash
ip addr show  # ou ifconfig
```
Cherchez l'adresse inet (ex: 192.168.1.x)

### Accéder depuis d'autres machines

Sur le même réseau, ouvrez un navigateur et allez à :
```
http://[IP_DU_SERVEUR]:8000
```

Exemple : `http://192.168.1.100:8000`

## 📖 Guide d'utilisation

### 1. Connexion

- Ouvrez l'application dans votre navigateur
- Connectez-vous avec un compte existant ou créez-en un nouveau
- **Inscription** : remplissez le formulaire d'inscription
- **Connexion** : utilisez votre nom d'utilisateur et mot de passe

### 2. Page principale

Après connexion, vous verrez :
- **Sidebar gauche** : Liste de vos conversations
- **Panneau principal** : Créer un nouveau salon ou démarrer une conversation privée

### 3. Créer une conversation

**Conversation privée** :
- Cliquez sur un utilisateur dans la liste
- Une conversation privée s'ouvre automatiquement

**Salon de groupe** :
- Entrez un nom pour le salon
- Cliquez sur "Créer le salon"

### 4. Envoyer des messages

Dans une conversation :
- **Texte** : Tapez dans la barre de saisie et appuyez sur Entrée
- **Image** : Cliquez sur l'icône 🖼️ et sélectionnez une image
- **Fichier** : Cliquez sur l'icône 📎 et sélectionnez un fichier
- **Message vocal** : 
  1. Cliquez sur l'icône 🎤
  2. Parlez dans votre micro
  3. Cliquez à nouveau pour arrêter et envoyer

### 5. Appels audio/vidéo

Dans une conversation :
- **Appel audio** : Cliquez sur "📞 Appel Audio"
- **Appel vidéo** : Cliquez sur "📹 Appel Vidéo"

**Pendant l'appel** :
- 🎤 : Activer/Couper le micro
- 📹 : Activer/Désactiver la vidéo
- 📵 : Terminer l'appel

**Note** : Votre navigateur demandera l'autorisation d'accéder à votre caméra/micro

## 🔧 Configuration pour PyCharm

### Créer une configuration de lancement

1. **Run > Edit Configurations...**
2. Cliquez sur **+** > **Python**
3. Configurez :
   - **Name** : Django Server
   - **Script path** : Naviguez vers `manage.py`
   - **Parameters** : `runserver 0.0.0.0:8000`
   - **Python interpreter** : Sélectionnez votre venv
   - **Working directory** : Le dossier `local_chat_app`

4. Cliquez sur **Apply** puis **OK**

Maintenant vous pouvez lancer le serveur avec le bouton ▶️ (Play) !

## 📁 Structure du projet

```
local_chat_app/
├── chat/                      # Application Django principale
│   ├── migrations/           # Migrations de base de données
│   ├── templates/            # Templates HTML
│   │   └── chat/
│   │       ├── base.html
│   │       ├── login.html
│   │       ├── register.html
│   │       ├── room_list.html
│   │       └── room_detail.html
│   ├── admin.py             # Configuration admin Django
│   ├── consumers.py         # Consumers WebSocket (Channels)
│   ├── models.py            # Modèles de données
│   ├── routing.py           # Routing WebSocket
│   ├── urls.py              # URLs de l'application
│   └── views.py             # Vues Django
├── chat_system/             # Configuration du projet
│   ├── asgi.py              # Configuration ASGI (Channels)
│   ├── settings.py          # Paramètres Django
│   ├── urls.py              # URLs principales
│   └── wsgi.py
├── media/                   # Fichiers uploadés (images, audio, etc.)
├── static/                  # Fichiers statiques CSS/JS
├── venv/                    # Environnement virtuel Python
├── db.sqlite3              # Base de données SQLite
├── manage.py               # Script de gestion Django
├── requirements.txt        # Dépendances Python
└── create_test_users.py   # Script de création d'utilisateurs test
```

## 🎨 Interface utilisateur

L'interface est moderne et responsive avec :
- Design inspiré de WhatsApp Web
- Dégradés de couleurs (violet/bleu)
- Animations fluides
- Responsive mobile
- Bulles de messages distinctes pour l'expéditeur et le destinataire

## 🔒 Sécurité

Pour une utilisation en production (non recommandé pour ce projet local) :
- Changez `SECRET_KEY` dans `settings.py`
- Définissez `DEBUG = False`
- Configurez `ALLOWED_HOSTS`
- Utilisez HTTPS
- Configurez un serveur TURN pour WebRTC derrière NAT

## 🐛 Dépannage

### Le serveur ne démarre pas
- Vérifiez que le port 8000 n'est pas déjà utilisé
- Assurez-vous que toutes les dépendances sont installées

### WebSocket ne se connecte pas
- Vérifiez que Channels est bien installé
- Consultez les logs du serveur dans le Terminal

### Les appels vidéo ne fonctionnent pas
- Autorisez l'accès à la caméra/micro dans votre navigateur
- WebRTC peut avoir des problèmes avec certains pare-feu
- Utilisez Chrome ou Firefox (meilleur support WebRTC)

### Les fichiers ne s'uploadent pas
- Vérifiez que le dossier `media/` existe et est accessible en écriture
- Consultez les logs du serveur pour les erreurs

## 📚 Ressources supplémentaires

- [Documentation Django](https://docs.djangoproject.com/)
- [Documentation Django Channels](https://channels.readthedocs.io/)
- [WebRTC Documentation](https://webrtc.org/getting-started/overview)

## 🤝 Contribution

Ce projet est à but éducatif. N'hésitez pas à :
- Améliorer le code
- Ajouter des fonctionnalités
- Corriger des bugs
- Améliorer l'interface

## 📝 Licence

Projet éducatif libre d'utilisation.

## ✨ Auteur

Système développé avec Django et amour 💙

---

**Bon chat ! 💬🎉**
