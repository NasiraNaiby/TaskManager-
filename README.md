# 📋 Task Manager — API REST

## 📌 Présentation du projet

Task Manager est une API REST développée dans le cadre de ma formation en développement Back-End.

Elle permet aux utilisateurs de gérer leurs tâches quotidiennes, de suivre leur progression et de gérer leurs échéances dans un environnement sécurisé.

Le projet repose sur une architecture monolithique modulaire, une base de données relationnelle et un système d'authentification avec JWT.

Swagger UI permet d'interagir directement avec l'API depuis un navigateur, sans interface Front-End supplémentaire.

## 🌐 Démonstration en ligne

L'API est déployée sur Render.

- **Application :** https://taskmanager-hibm.onrender.com
- **Swagger UI :** https://taskmanager-hibm.onrender.com/docs
- **Health Check :** https://taskmanager-hibm.onrender.com/health
- **OpenAPI :** https://taskmanager-hibm.onrender.com/openapi.json

Le premier accès peut être plus lent en raison de la mise en veille du service gratuit de Render.

## 🎯 Besoin métier

**Public cible :** les personnes souhaitant mieux organiser leurs activités quotidiennes et respecter leurs échéances.

**Problématique :** les utilisateurs peuvent rencontrer des difficultés à organiser leurs tâches et à suivre leur progression.

**Solution :** proposer une API centralisée permettant de gérer les tâches personnelles, leurs échéances et leur avancement.

**Valeur métier :** améliorer l'organisation quotidienne, faciliter le suivi des activités et favoriser le respect des délais.

## ⚙️ Fonctionnalités réalisées

- [x] Création d'un compte utilisateur.
- [x] Authentification avec JWT.
- [x] Création d'une tâche.
- [x] Consultation des tâches personnelles.
- [x] Consultation d'une tâche spécifique.
- [x] Modification d'une tâche.
- [x] Suppression d'une tâche.
- [x] Gestion des statuts.
- [x] Gestion des dates et heures d'échéance.
- [x] Isolation des données entre les utilisateurs.
- [x] Filtrage des tâches par statut.
- [x] Pagination des résultats.
- [x] Validation des données.
- [x] Documentation interactive Swagger.
- [x] Tests automatisés.
- [x] Journalisation des requêtes HTTP.
- [x] Sauvegarde et test de restauration.
- [x] Déploiement Cloud.

## 🛠️ Technologies utilisées

| Domaine | Technologies |
|---|---|
| Langage | Python |
| Back-End | FastAPI |
| Serveur ASGI | Uvicorn |
| Base de données | SQLite |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Validation des données | Pydantic, Email Validator |
| Authentification | JWT, PyJWT |
| Hachage des mots de passe | Argon2id, Pwdlib |
| Tests | Pytest, HTTPX |
| Documentation API | Swagger UI, OpenAPI |
| Modélisation | Looping |
| Versionnement | Git, GitHub |
| Méthodologie | TDD, GitHub Flow |
| Signature des commits | GPG |
| Monitoring | Python Logging, Render Logs |
| Cloud | Render |
| Sauvegarde | SQLite Backup API |

## 📝 Justification des choix techniques

### Correspondance entre les besoins métier et les choix techniques

| Besoin métier | Solution technique |
|---|---|
| Organiser les tâches | API REST et opérations CRUD |
| Suivre leur progression | Gestion des statuts |
| Gérer les échéances | Champ `due_at` |
| Protéger les données personnelles | JWT et contrôle de propriété |
| Sécuriser les mots de passe | Argon2id |
| Garantir la cohérence des données | Contraintes SQL et Pydantic |
| Faciliter la maintenance | Architecture en couches |
| Limiter les régressions | TDD et tests automatisés |
| Optimiser les requêtes | Pagination, filtrage et index |
| Limiter les risques de perte de données | Sauvegarde et restauration |
| Rendre l'API accessible en ligne | Render |

### Python et FastAPI

Python a été choisi pour sa lisibilité, sa simplicité et la richesse de son écosystème.

FastAPI facilite le développement d'une API REST, la validation des données, la gestion des dépendances et la génération automatique de la documentation OpenAPI.

### SQLite

SQLite a été choisi pour sa simplicité, sa légèreté et son intégration avec Python.

Il ne nécessite pas de serveur de base de données supplémentaire, ce qui réduit la complexité technique et les ressources nécessaires au MVP.

Ce choix a été accepté par le formateur sous réserve de justifier ses limites.

SQLite ne dispose pas d'un système natif de rôles et de permissions SQL comparable à PostgreSQL. Les autorisations sont donc contrôlées au niveau de l'application.

### SQLAlchemy

SQLAlchemy permet de représenter les tables sous forme de modèles Python, de gérer les relations et de faciliter les opérations CRUD.

Les repositories permettent de séparer l'accès aux données de la logique métier.

### Alembic

Alembic permet de versionner et de reproduire les modifications du schéma de la base de données.

Les migrations sont enregistrées dans Git afin de garantir leur traçabilité et leur reproductibilité.

### Swagger UI

Swagger UI permet de consulter et de tester les endpoints sans développer une interface Front-End supplémentaire.

Ce choix respecte le périmètre du projet et le principe KISS — Keep It Simple, Stupid.

## 🏗️ Architecture de l'application

Le projet repose sur une architecture monolithique modulaire organisée en couches.

```mermaid
flowchart TD
    U[Utilisateur - Swagger UI] --> A[FastAPI - Routers]
    A --> V[Pydantic - Validation]
    A --> SEC[JWT et Argon2id]
    A --> S[Services métier]
    A --> R[Repositories]
    SEC --> R
    S --> M[Modèles SQLAlchemy]
    R --> M
    R --> D[(SQLite)]
    AL[Alembic - Migrations] --> D
```

### Responsabilités des couches

| Couche | Responsabilité |
|---|---|
| Routers | Gestion des requêtes et réponses HTTP |
| Services | Application des règles métier |
| Repositories | Accès aux données |
| Models | Modélisation des entités et relations |
| Schemas | Validation des données |
| Security | Authentification et contrôle des accès |
| Database | Connexion et gestion des sessions |
| Migrations | Versionnement du schéma |
| Scripts | Sauvegarde et test de restauration |
| Tests | Validation automatisée des comportements |

Cette séparation facilite la maintenance et permet de tester les règles métier sans connexion directe à la base de données.

### Structure du projet

```text
TaskManager-/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── security.py
│   ├── models/
│   │   ├── user.py
│   │   ├── task.py
│   │   ├── reminder.py
│   │   └── notification.py
│   ├── schemas/
│   │   ├── user_schema.py
│   │   └── task_schema.py
│   ├── routers/
│   │   ├── auth_router.py
│   │   └── task_router.py
│   ├── services/
│   │   └── task_service.py
│   ├── repo/
│   │   ├── user_repo.py
│   │   └── task_repo.py
│   └── scripts/
│       ├── backup.py
│       └── restor_test.py
├── migrations/
│   └── versions/
├── tests/
│   ├── test_database.py
│   ├── test_task_service.py
│   └── test_api.py
├── docs/
│   ├── architecture.md
│   └── deployment.md
├── alembic.ini
├── requirements.txt
├── .gitignore
└── README.md
```

Documentation détaillée : [Architecture technique](docs/architecture.md).

## 🗄️ Modélisation de la base de données

La conception de la base de données a été réalisée avec Looping en s'appuyant sur les modèles MCD, MLD et MPD.

### Tables de la base de données

| Table | Clé primaire | Description |
|---|---|---|
| users | user_id | Informations des utilisateurs |
| tasks | task_id | Tâches personnelles |
| reminders | reminder_id | Structure des rappels |
| notifications | notification_id | Structure des notifications |

Les quatre tables sont présentes dans le schéma de la base de données. Le périmètre fonctionnel du MVP concerne les utilisateurs et les tâches. Les rappels et notifications ne disposent pas de logique métier ni d'endpoints opérationnels.

### Diagramme relationnel

```mermaid
erDiagram
    USERS ||--o{ TASKS : possede
    TASKS ||--o{ REMINDERS : contient
    REMINDERS ||--o| NOTIFICATIONS : genere

    USERS {
        int user_id PK
        string username
        string email UK
        string password_hash
        datetime created_at
    }

    TASKS {
        int task_id PK
        int user_id FK
        string title
        text description
        string status
        datetime due_at
        datetime created_at
        datetime updated_at
    }

    REMINDERS {
        int reminder_id PK
        int task_id FK
        datetime remind_at
        string status
        datetime created_at
    }

    NOTIFICATIONS {
        int notification_id PK
        int reminder_id FK,UK
        string message
        datetime created_at
        datetime read_at
    }
```

### Intégrité des données

- Clés primaires et étrangères.
- Contraintes `NOT NULL`.
- Unicité des adresses e-mail.
- Contraintes `CHECK` sur les statuts.
- Suppression en cascade des données associées.
- Activation des clés étrangères SQLite.
- Unicité de la relation entre un rappel et sa notification.
- Index sur les colonnes utilisées pour les recherches.

### Migrations

La migration initiale Alembic crée les quatre tables, leurs relations, leurs contraintes et leurs index.

Révision initiale : `0ff6e4abf495`.

La cohérence du schéma a été vérifiée avec les commandes :

```bash
alembic current
alembic check
```

## 🧩 Règles métier

- Le titre d'une tâche est obligatoire.
- Un titre vide ou composé uniquement d'espaces est refusé.
- Une tâche appartient à un seul utilisateur.
- Un utilisateur ne peut accéder qu'à ses propres tâches.
- Une nouvelle tâche possède par défaut le statut `pending`.
- L'adresse e-mail doit être valide et unique.
- Le mot de passe doit contenir entre 8 et 128 caractères.
- La description et la date d'échéance sont facultatives.

### Statuts des tâches

| Statut | Signification |
|---|---|
| pending | En attente |
| in_progress | En cours |
| completed | Terminée |

## 🔐 Sécurité et confidentialité

### Authentification

L'utilisateur crée un compte puis se connecte avec son adresse e-mail et son mot de passe.

Les mots de passe sont hachés avec Argon2id avant leur enregistrement dans la base de données.

Après une authentification réussie, un token JWT signé avec l'algorithme HS256 est généré.

Le token possède une durée de validité de 30 minutes.

### Autorisation

Les endpoints de gestion des tâches nécessitent un token valide.

L'identifiant de l'utilisateur est extrait du token et utilisé pour filtrer les requêtes vers la base de données.

Un utilisateur ne peut pas accéder aux tâches d'un autre utilisateur, même s'il connaît leur identifiant.

Une tâche inexistante ou appartenant à un autre utilisateur retourne une erreur HTTP 404.

### Flux d'authentification

```mermaid
sequenceDiagram
    participant U as Utilisateur
    participant A as FastAPI
    participant S as Security
    participant D as SQLite

    U->>A: POST /auth/login
    A->>D: Recherche utilisateur
    D-->>A: Utilisateur et hash
    A->>S: Vérification du mot de passe
    S-->>A: Génération JWT
    A-->>U: Access token
    U->>A: Requête avec Bearer Token
    A->>S: Validation JWT
    A->>D: Recherche filtrée par user_id
    D-->>A: Données autorisées
    A-->>U: Réponse HTTP
```

### Mesures de sécurité

- Hachage des mots de passe avec Argon2id.
- Validation et expiration des tokens JWT.
- Contrôle de propriété des ressources.
- Validation des données avec Pydantic.
- Requêtes paramétrées via SQLAlchemy.
- Gestion de la clé secrète avec une variable d'environnement.
- Exclusion des secrets, bases locales et sauvegardes de Git.
- Utilisation de HTTPS sur Render.
- Journalisation sans enregistrement des mots de passe ni des tokens.

### Principe du moindre privilège

Chaque utilisateur possède uniquement les droits nécessaires à la gestion de ses propres tâches.

Aucun rôle administrateur supplémentaire n'est nécessaire dans le périmètre du MVP.

Les autorisations sont gérées au niveau applicatif, car SQLite ne dispose pas de rôles SQL natifs.

## 🌐 API REST

### Endpoints disponibles

| Méthode | Endpoint | Description | Authentification |
|---|---|---|---|
| GET | `/` | Accueil | Non |
| GET | `/health` | Vérification du fonctionnement | Non |
| POST | `/auth/register` | Inscription | Non |
| POST | `/auth/login` | Connexion | Non |
| GET | `/tasks/` | Liste des tâches personnelles | Oui |
| POST | `/tasks/` | Création d'une tâche | Oui |
| GET | `/tasks/{task_id}` | Consultation d'une tâche | Oui |
| PATCH | `/tasks/{task_id}` | Modification d'une tâche | Oui |
| DELETE | `/tasks/{task_id}` | Suppression d'une tâche | Oui |

### Exemple d'inscription

`POST /auth/register`

```json
{
  "username": "demo",
  "email": "demo@example.com",
  "password": "ExamplePassword123!"
}
```

### Exemple de connexion

`POST /auth/login`

La connexion utilise le format `application/x-www-form-urlencoded`.

```text
username=demo@example.com
password=ExamplePassword123!
```

Exemple de réponse :

```json
{
  "access_token": "<token_jwt>",
  "token_type": "bearer"
}
```

Le token doit être transmis dans l'en-tête HTTP des requêtes protégées :

```text
Authorization: Bearer <token_jwt>
```

Dans Swagger UI, le bouton **Authorize** permet de s'authentifier en utilisant l'adresse e-mail dans le champ `username`.

### Exemple de création d'une tâche

`POST /tasks/`

```json
{
  "title": "Réviser Python",
  "description": "Revoir les concepts de FastAPI",
  "due_at": "2027-01-15T18:00:00"
}
```

La tâche est créée avec le statut `pending`.

### Exemple de modification

`PATCH /tasks/{task_id}`

```json
{
  "status": "completed"
}
```

### Pagination et filtrage

```text
GET /tasks/?skip=0&limit=20&status=pending
```

| Paramètre | Description |
|---|---|
| skip | Nombre de résultats à ignorer, minimum 0 |
| limit | Nombre de résultats, 20 par défaut et 100 maximum |
| status | Filtrage facultatif par statut |

Les résultats sont triés par identifiant de tâche afin de garantir un ordre stable.

### Codes HTTP

| Code | Signification |
|---|---|
| 200 | Requête réussie |
| 201 | Ressource créée |
| 204 | Suppression réussie |
| 401 | Authentification absente ou invalide |
| 404 | Ressource inexistante ou inaccessible |
| 409 | Adresse e-mail déjà utilisée |
| 422 | Données invalides |
| 500 | Erreur interne du serveur |

## 🧪 Tests et méthodologie TDD

Le développement des règles métier s'appuie sur la méthodologie Test-Driven Development.

### Cycle TDD

1. **Red :** écrire un test qui échoue.
2. **Green :** développer le code minimum nécessaire pour réussir le test.
3. **Refactor :** améliorer le code lorsque cela est nécessaire, sans modifier son comportement.

Les étapes Red et Green ont été enregistrées dans des commits distincts afin de conserver une preuve de la démarche TDD.

Conformément aux échanges avec le formateur, aucune refactorisation artificielle n'a été réalisée lorsqu'aucune amélioration significative n'était nécessaire.

### Tests unitaires

Fichier : `tests/test_task_service.py`

- Création d'une tâche valide.
- Refus d'un titre vide.
- Refus d'un titre composé uniquement d'espaces.
- Statut par défaut.
- Filtrage des tâches par utilisateur.
- Vérification de la propriété d'une tâche.
- Modification d'une tâche.
- Refus d'un statut invalide.
- Refus de modification par un autre utilisateur.

### Tests de la base de données

Fichier : `tests/test_database.py`

- Création d'un utilisateur.
- Création d'une tâche.
- Vérification des clés étrangères.
- Vérification des contraintes de statut.
- Vérification de la suppression en cascade via l'ORM.
- Refus des adresses e-mail en double.

### Tests d'intégration API

Fichier : `tests/test_api.py`

- Disponibilité de l'API.
- Refus d'accès sans authentification.
- Validation des adresses e-mail.
- Inscription.
- Connexion.
- Refus d'identifiants incorrects.
- Cycle CRUD complet.
- Isolation des données entre utilisateurs.
- Filtrage des tâches par statut.

Les tests d'intégration utilisent une base SQLite en mémoire afin de ne pas modifier les données de développement.

## ⚡ Performance et numérique responsable

### Optimisations réalisées

- Pagination des résultats.
- Limitation à 100 tâches par requête.
- Filtrage directement dans la base de données.
- Index sur les clés étrangères utilisées dans les recherches.
- Requêtes limitées aux tâches de l'utilisateur authentifié.
- Absence de chargement inutile des relations dans les endpoints du MVP.

### Vérification du plan d'exécution

La commande SQLite suivante a été utilisée pour analyser une requête :

```sql
EXPLAIN QUERY PLAN
SELECT *
FROM tasks
WHERE user_id = 1
ORDER BY task_id
LIMIT 20;
```

Résultat observé :

```text
SEARCH tasks USING INDEX ix_tasks_user_id (user_id=?)
```

Ce résultat confirme que SQLite utilise l'index sur `user_id` pour cette requête. Aucun benchmark comparatif de temps d'exécution n'a été réalisé.

### Numérique responsable

Le projet privilégie une architecture simple et adaptée aux besoins réels.

- Monolithe modulaire plutôt que microservices.
- SQLite sans serveur de base de données supplémentaire.
- Swagger UI plutôt qu'un Front-End dédié.
- Pagination pour limiter les transferts de données.
- Absence de cache distribué non nécessaire.
- Absence de services et de processus supplémentaires inutiles.
- Hébergement adapté à la taille du MVP.

Ces choix permettent de limiter la complexité technique et les ressources nécessaires au fonctionnement du projet.

## 📊 Journalisation et monitoring

Un middleware FastAPI permet de journaliser les requêtes HTTP.

Les informations enregistrées sont :

- Méthode HTTP.
- Chemin de la requête.
- Code de réponse HTTP.
- Temps de traitement en millisecondes.
- Erreurs internes.

Exemple de journal :

```text
GET /tasks/ | Status: 200 | Duration: 12.50 ms
```

Les logs sont consultables dans le terminal en local et dans le tableau de bord Render.

L'endpoint `/health` permet de vérifier que l'application répond correctement.

```json
{
  "status": "ok"
}
```

Ce contrôle vérifie le fonctionnement de l'application, mais ne constitue pas un contrôle complet de la disponibilité de la base de données.

## 💾 Sauvegarde et restauration

Deux scripts permettent de gérer la sauvegarde et de tester la restauration de la base SQLite.

### Sauvegarde

```bash
python app/scripts/backup.py
```

Le script utilise l'API de sauvegarde SQLite, crée un fichier horodaté dans le dossier `backups/` et vérifie son intégrité.

### Test de restauration

```bash
python app/scripts/restor_test.py
```

Le script sélectionne la dernière sauvegarde, la restaure dans une base en mémoire et vérifie son intégrité ainsi que la présence des tables.

La base de données principale n'est pas écrasée pendant ce test.

Les sauvegardes sont exclues du versionnement Git afin de protéger les données personnelles.

Les sauvegardes sont manuelles et locales. Elles ne constituent pas un système de sauvegarde automatique externalisé.

## ☁️ Déploiement Cloud

L'application a été déployée sur Render.

Microsoft Azure avait initialement été étudié, mais un problème d'accès au tenant Microsoft Entra a empêché son utilisation.

Render a été retenu pour sa simplicité de configuration et son intégration avec GitHub.

### Configuration du déploiement

| Paramètre | Configuration |
|---|---|
| Plateforme | Render |
| Type de service | Web Service |
| Runtime | Python |
| Branche | main |
| Région | Frankfurt |
| Offre | Free |
| Mémoire | 512 MB |
| Serveur | Uvicorn |
| Base de données | SQLite |
| Protocole | HTTPS |
| Secret | Variable d'environnement SECRET_KEY |

### Commande de build

```bash
pip install -r requirements.txt
```

### Commande de démarrage

```bash
alembic upgrade head && uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Architecture Cloud

```mermaid
flowchart TD
    U[Utilisateur] -->|HTTPS| R[Render Web Service]
    G[GitHub - main] -->|Déploiement| R
    R --> A[FastAPI - Uvicorn]
    A --> D[(SQLite)]
    A --> L[Render Logs]
    U -->|Health Check| A
```

### Disponibilité et résilience

Le déploiement comprend une instance applicative, une connexion HTTPS, la gestion des secrets par variables d'environnement, les migrations automatiques au démarrage et la consultation des logs.

Les scripts locaux de sauvegarde et de restauration permettent de vérifier la récupération des données.

### Limites du déploiement

- L'offre gratuite peut mettre le service en veille.
- Le redémarrage du service peut entraîner un délai au premier accès.
- Le stockage SQLite sur l'offre gratuite de Render est éphémère.
- Les données locales et les données hébergées sont indépendantes.
- L'architecture ne dispose pas de redondance ni de haute disponibilité.

Le déploiement est adapté à une démonstration pédagogique du MVP.

Le démarrage du service, les migrations, Swagger UI et l'endpoint `/health` ont été vérifiés en ligne. Les tests fonctionnels automatisés ont été réalisés dans l'environnement local.

Documentation détaillée : [Déploiement Cloud](docs/deployment.md).

## 🔄 Versionnement et méthodologie Git

Le projet utilise Git et GitHub avec la méthodologie GitHub Flow.

Le développement a été organisé en branches dédiées :

| Branche | Responsabilité |
|---|---|
| main | Version principale du projet |
| database | Modèles, base de données et migrations |
| tasks | Règles métier et TDD |
| api | API REST, authentification et tests |
| deployment | Sauvegarde et restauration |
| docs | Documentation technique et Cloud |

Les modifications ont été intégrées à la branche principale à l'aide de Pull Requests.

GitHub Flow a été choisi pour isoler les développements, faciliter la vérification des modifications et conserver une branche principale stable.

Contrairement au Trunk-Based Development, cette organisation permet de séparer les fonctionnalités dans des branches dédiées avant leur intégration.

Les commits Red et Green permettent également de retracer la démarche TDD.

### Signature des commits

Une clé GPG a été générée et configurée dans Git et GitHub afin de permettre la signature numérique des commits.

La signature automatique des nouveaux commits a été activée pendant la phase finale du projet.

Les commits réalisés avant cette configuration ne sont pas signés rétroactivement.

## 🚀 Installation et lancement

### Prérequis

- Python 3.10 ou supérieur, compatible avec les dépendances du projet.
- Git.
- Un environnement de développement, par exemple VS Code.

### 1. Cloner le projet

```bash
git clone https://github.com/NasiraNaiby/TaskManager-.git
cd TaskManager-
```

### 2. Créer un environnement virtuel

```bash
python -m venv .venv
```

Windows PowerShell :

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS :

```bash
source .venv/bin/activate
```

### 3. Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

### 4. Configurer la clé secrète JWT

Windows PowerShell :

```powershell
$env:SECRET_KEY = (python -c "import secrets; print(secrets.token_hex(32))")
```

Linux / macOS :

```bash
export SECRET_KEY=$(python -c "import secrets; print(secrets.token_hex(32))")
```

La clé secrète ne doit jamais être enregistrée dans Git.

Elle doit être définie avant le démarrage de l'application et l'exécution des tests.

La génération d'une nouvelle clé invalide les tokens JWT précédemment créés.

### 5. Appliquer les migrations

```bash
alembic upgrade head
```

Cette commande crée ou met à jour la structure de la base de données.

### 6. Lancer le serveur

```bash
python -m uvicorn app.main:app --port 8001
```

Application : http://127.0.0.1:8001

Swagger UI : http://127.0.0.1:8001/docs

Health Check : http://127.0.0.1:8001/health

### 7. Exécuter les tests

Dans un terminal disposant de l'environnement virtuel actif et de la variable `SECRET_KEY` :

```bash
python -m pytest -v
```

### Gestion des migrations

Pour générer une migration après une modification des modèles :

```bash
alembic revision --autogenerate -m "Description de la modification"
```

Après vérification du fichier généré :

```bash
alembic upgrade head
```

## 📚 Documentation

- [Architecture technique](docs/architecture.md)
- [Déploiement Cloud — Render](docs/deployment.md)
- [Documentation interactive Swagger](https://taskmanager-hibm.onrender.com/docs)
- [Spécification OpenAPI](https://taskmanager-hibm.onrender.com/openapi.json)

## 🎓 Objectifs pédagogiques

Ce projet m'a permis de mettre en pratique les compétences suivantes :

- Développement d'une API REST.
- Architecture logicielle et séparation des responsabilités.
- Identification des besoins métier.
- Modélisation et gestion des bases de données.
- Utilisation d'un ORM et des migrations.
- Authentification et autorisation.
- Sécurité des applications web.
- Tests unitaires et tests d'intégration.
- Méthodologie TDD.
- Git, GitHub Flow et Pull Requests.
- Signature numérique des commits.
- Optimisation des requêtes.
- Numérique responsable.
- Sauvegarde et restauration.
- Déploiement Cloud et monitoring.

## 📍 État du projet

Le MVP de Task Manager API est développé et déployé.

Le projet propose une API REST fonctionnelle pour la gestion sécurisée des tâches personnelles, avec authentification, autorisation, persistance des données, tests automatisés et documentation technique.

Le périmètre réalisé correspond aux objectifs pédagogiques du projet Back-End.

**Statut : MVP réalisé — Déploiement Cloud effectué.**
