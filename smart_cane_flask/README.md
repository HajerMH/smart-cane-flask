# 🦯 Smart Cane – Application Web

Application web de gestion et de supervision d'une canne intelligente destinée à améliorer la sécurité et l'autonomie des personnes malvoyantes.

L'application propose une interface permettant de gérer les utilisateurs, les appareils connectés, les contacts d'urgence, les notifications et les événements d'urgence.

## ✨ Fonctionnalités

- **Authentification** : création de compte et connexion.
- **Dashboard** : aperçu général de l'activité.
- **Gestion des appareils** : suivi des appareils associés à l'utilisateur.
- **Navigation** : interface dédiée aux fonctionnalités de navigation.
- **Gestion des urgences** : consultation des événements d'urgence.
- **Contacts d'urgence** : ajout et gestion des contacts.
- **Notifications** : consultation des notifications.
- **Paramètres** : gestion des préférences utilisateur.
- **Multilingue** : anglais, français et arabe.

## 🛠️ Technologies utilisées

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate / Alembic
- Flask-Login
- Flask-Babel
- Flask-SocketIO
- SQLite
- HTML, CSS et JavaScript

## 📁 Structure du projet

```text
smart_cane_flask/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── static/
│   │   ├── css/
│   │   └── js/
│   ├── templates/
│   └── __init__.py
│
├── migrations/
│   └── versions/
│
├── config.py
├── run.py
├── requirements.txt
├── babel.cfg
├── .gitignore
└── README.md
```

## 💻 Installation

### 1. Prérequis

Installer les éléments suivants :

- Python 3.11 recommandé.
- Git (facultatif si le projet est téléchargé en ZIP).
- Visual Studio Code (recommandé).

Vérifier l'installation de Python :

```bash
python --version
```

### 2. Télécharger le projet

Cloner le dépôt GitHub :

```bash
git clone https://github.com/HajerMH/smart-cane-flask.git
```

Entrer dans le dossier de l'application :

```bash
cd smart-cane-flask/smart_cane_flask
```

Si le projet est téléchargé en ZIP, extraire l'archive puis ouvrir le dossier `smart_cane_flask` dans VS Code.

### 3. Créer un environnement virtuel

```bash
python -m venv .venv
```

Activer l'environnement sous Windows PowerShell :

```powershell
.venv\Scripts\Activate.ps1
```

Si PowerShell bloque l'activation :

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.venv\Scripts\Activate.ps1
```

### 4. Installer les dépendances

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## ⚙️ Configuration

L'application utilise le fichier `config.py` pour sa configuration.

Pour un environnement local, définir une clé secrète dans une variable d'environnement :

```powershell
$env:SECRET_KEY = "replace-with-a-long-random-secret"
```

Ne jamais partager une vraie clé secrète ou un fichier `.env` contenant des informations confidentielles.

La base de données SQLite est configurée dans le projet.

## 🗄️ Base de données

Le projet utilise Flask-Migrate et Alembic pour gérer les évolutions de la base de données.

Pour appliquer les migrations manuellement :

```bash
flask --app run.py db upgrade
```

Les fichiers de migration sont conservés dans le dossier `migrations/versions/`.

**Important :** ne pas supprimer ce dossier. Il contient l'historique des modifications de la base de données.

## ▶️ Lancer l'application

Vérifier que l'environnement virtuel est activé, puis exécuter :

```bash
python run.py
```

Ouvrir ensuite le navigateur à l'adresse :

**http://127.0.0.1:5000**

Créer un compte depuis la page d'inscription pour accéder au dashboard.

## 🌐 Déploiement en ligne

L'application peut être déployée sur Render.

Site de démonstration :

https://smart-cane-flask.onrender.com

Dépôt GitHub :

https://github.com/HajerMH/smart-cane-flask

Le déploiement nécessite une configuration correcte des variables d'environnement et de la base de données.

**Attention :** une base SQLite stockée sur le système de fichiers éphémère d'un hébergement gratuit peut perdre ses données lors d'un redémarrage ou d'un redéploiement. Pour conserver les comptes et les données, configurer un stockage persistant ou utiliser PostgreSQL.

## 🔒 Sécurité

- Ne jamais publier les mots de passe.
- Ne jamais publier les clés secrètes.
- Ne pas envoyer le dossier `.venv`.
- Ne pas envoyer le fichier `.env`.
- Ne pas publier les données personnelles ou les bases de données contenant des informations privées.

## 👩‍💻 Auteur

Projet : **Smart Cane**

Développement : Projet académique / prototype d'assistance pour personnes malvoyantes.

## 📄 Licence

Projet académique. Toute réutilisation ou redistribution doit être effectuée avec l'accord des auteurs du projet.
