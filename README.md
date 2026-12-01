# 📋 Task Manager — Application Web

## 📌 Présentation du projet

Task Manager est une application web Full-Stack développée dans le cadre de ma formation en développement Back-End.

L'objectif est de créer une application simple, sécurisée et évolutive permettant aux utilisateurs d'organiser leurs tâches quotidiennes, de suivre leur progression et de ne pas oublier leurs activités importantes.

Les utilisateurs pourront accéder à l'application directement depuis leur navigateur web.

## 🎯 Besoin métier

**Public cible :** les personnes souhaitant mieux organiser leurs activités quotidiennes et respecter leurs échéances.

**Problématique :** les utilisateurs peuvent oublier certaines tâches importantes ou rencontrer des difficultés à organiser leurs activités.

**Solution :** proposer une application centralisée permettant de gérer les tâches personnelles, de suivre leur avancement et de programmer des rappels personnalisés.

**Valeur métier :** améliorer l'organisation quotidienne, réduire les oublis et faciliter le respect des délais.

## ⚙️ Fonctionnalités prévues

### MVP — Fonctionnalités principales

- Créer une nouvelle tâche.
- Consulter la liste des tâches.
- Modifier une tâche existante.
- Supprimer une tâche.
- Modifier le statut d'une tâche.
- Marquer une tâche comme terminée.
- Définir une date et une heure d'échéance.
- Créer un compte utilisateur.
- Se connecter à son compte.
- Accéder uniquement à ses propres tâches.

### Fonctionnalités complémentaires

- Filtrer les tâches par statut.
- Paginer les résultats.
- Programmer des rappels personnalisés.
- Recevoir des notifications dans l'application.
- Consulter les notifications reçues.
- Marquer une notification comme lue.

Les rappels et les notifications seront développés après la réalisation du MVP, selon le temps disponible.

## 🔔 Notifications et rappels

Le système intégrera une fonctionnalité de notifications et de rappels personnalisés.

Les utilisateurs pourront définir une date et une heure pour recevoir un rappel concernant une tâche à effectuer.

Un planificateur de tâches, tel qu'APScheduler, pourra être utilisé pour vérifier les rappels arrivés à échéance et générer les notifications correspondantes.

Dans une première version, les notifications seront accessibles directement dans l'application. L'envoi par e-mail ou Web Push pourra être envisagé ultérieurement.

## 🛠️ Technologies choisies

| Domaine | Technologies |
|---|---|
| Front-End | HTML, CSS, JavaScript |
| Back-End | Python, FastAPI |
| Serveur | Uvicorn |
| Base de données | SQLite |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Validation des données | Pydantic |
| Authentification | JWT |
| Hachage des mots de passe | Argon2id |
| Tests | Pytest, HTTPX |
| Documentation API | Swagger, OpenAPI |
| Versionnement | Git, GitHub |
| Méthodologie | TDD, GitHub Flow |
| Notifications | APScheduler (envisagé) |
| Monitoring | Python Logging, Azure Monitor (envisagé) |
| Cloud | Microsoft Azure (envisagé) |

## 📝 Justification des choix techniques

### Front-End : HTML, CSS et JavaScript

Ces technologies permettent de créer une interface web simple, légère, responsive et interactive.

JavaScript permet de communiquer avec le Back-End grâce à l'API Fetch, sans nécessiter de framework supplémentaire.

### Back-End : Python et FastAPI

Python a été choisi pour sa syntaxe claire, sa facilité d'apprentissage et la richesse de son écosystème.

FastAPI permet de développer une API REST performante, de valider les données et de générer automatiquement une documentation Swagger.

### Base de données : SQLite

SQLite a été choisi pour sa simplicité, sa légèreté et son intégration avec Python.

Il ne nécessite pas de serveur de base de données supplémentaire et convient aux besoins du MVP.

Une migration vers PostgreSQL pourra être envisagée si le projet nécessite davantage de connexions simultanées ou une gestion native des rôles et des permissions SQL.

### ORM : SQLAlchemy

SQLAlchemy permet de représenter les tables de la base de données sous forme de modèles Python, de gérer les relations et de faciliter les opérations CRUD.

Il permet également de séparer l'accès aux données de la logique métier.

### Migrations : Alembic

Alembic permet de gérer et de versionner les modifications de la structure de la base de données.

Il facilite l'ajout de tables, de colonnes, de contraintes et d'index sans devoir systématiquement recréer la base de données.

Les fichiers de migration seront enregistrés dans Git afin de garantir la traçabilité et la reproductibilité des modifications.

### Tests : Pytest et TDD

Pytest permet d'automatiser les tests des fonctionnalités et des règles métier.

La méthodologie TDD permet de développer les fonctionnalités en suivant le cycle Red, Green, Refactor.

## 🏗️ Architecture de l'application

Le projet repose sur une architecture monolithique organisée en couches :

- **Présentation :** interface utilisateur HTML, CSS et JavaScript.
- **API :** routes FastAPI et gestion des requêtes HTTP.
- **Services métier :** application des règles métier.
- **Repositories :** accès aux données avec SQLAlchemy.
- **Persistance :** base de données SQLite.

Flux de communication :

Utilisateur → Front-End → API REST → Services métier → Repository → SQLite.

Cette architecture facilite la maintenance, les tests et l'évolution de l'application.

## 🗄️ Modélisation de la base de données

La conception de la base de données repose sur :

- MCD — Modèle Conceptuel de Données.
- MLD — Modèle Logique de Données.
- MPD — Modèle Physique de Données.

### Tables prévues

| Table | Description |
|---|---|
| users | Informations des utilisateurs |
| tasks | Tâches personnelles |
| reminders | Rappels programmés |
| notifications | Notifications générées |

### Relations

- Un utilisateur peut posséder plusieurs tâches.
- Une tâche appartient à un seul utilisateur.
- Une tâche peut posséder plusieurs rappels.
- Un rappel appartient à une seule tâche.
- Un rappel peut générer au maximum une notification.

## 🧩 Règles métier

- Le titre d'une tâche est obligatoire.
- Une tâche appartient à un utilisateur identifié.
- Un utilisateur ne peut accéder qu'à ses propres tâches.
- Une tâche peut avoir trois statuts : `pending`, `in_progress` et `completed`.
- Un rappel doit être programmé à une date future.
- Une tâche terminée ne doit plus déclencher de nouveau rappel.
- Un rappel ne doit pas générer plusieurs notifications identiques.

## 🔐 Sécurité et confidentialité

Les mesures de sécurité prévues sont :

- Authentification des utilisateurs avec JWT.
- Hachage des mots de passe avec Argon2id.
- Vérification des autorisations sur les routes protégées.
- Validation des données avec Pydantic.
- Protection contre les injections SQL grâce aux requêtes paramétrées.
- Gestion des secrets avec des variables d'environnement.
- Principe du moindre privilège.
- Utilisation de HTTPS en production.
- Gestion sécurisée des erreurs et des logs.
- Sauvegarde et restauration de la base de données.

SQLite ne dispose pas d'un système natif de rôles SQL. Les permissions seront donc principalement contrôlées au niveau de l'application et du fichier de base de données. Le choix de SQLite reste à valider avec le formateur concernant cette exigence.

## 🌐 API REST

### Endpoints prévus

| Méthode | Endpoint | Description |
|---|---|---|
| GET | / | Accueil de l'API |
| GET | /health | Vérification du fonctionnement |
| POST | /auth/register | Inscription |
| POST | /auth/login | Connexion |
| GET | /tasks | Liste des tâches |
| GET | /tasks/{id} | Consulter une tâche |
| POST | /tasks | Créer une tâche |
| PATCH | /tasks/{id} | Modifier une tâche |
| DELETE | /tasks/{id} | Supprimer une tâche |
| POST | /tasks/{id}/reminders | Créer un rappel |
| GET | /notifications | Consulter les notifications |

Les routes liées aux tâches, rappels et notifications seront protégées par authentification.

La documentation Swagger sera accessible à l'adresse :

http://127.0.0.1:8000/docs

## 🧪 Tests et méthodologie TDD

Le développement s'appuiera sur le cycle :

1. **Red :** écrire un test qui échoue.
2. **Green :** développer le code nécessaire pour réussir le test.
3. **Refactor :** améliorer le code sans modifier son comportement.

### Tests prévus

- Création d'une tâche valide.
- Refus d'une tâche avec un titre vide.
- Modification du statut d'une tâche.
- Refus d'accès aux tâches d'un autre utilisateur.
- Vérification des routes protégées.
- Validation des rappels.
- Vérification des migrations.

## ⚡ Performance et numérique responsable

Afin de limiter la consommation de ressources et d'améliorer les performances :

- Utiliser une interface web légère.
- Limiter les requêtes inutiles.
- Mettre en place la pagination.
- Ajouter des index adaptés aux requêtes.
- Éviter les problèmes de requêtes N+1.
- Charger uniquement les données nécessaires.
- Mesurer les performances avant d'ajouter des optimisations complexes.

## ☁️ Déploiement, disponibilité et monitoring

Une stratégie de déploiement sur Microsoft Azure est envisagée.

Les services étudiés sont :

- Azure App Service pour l'hébergement de l'application.
- Azure Monitor pour la surveillance.
- Python Logging pour la journalisation.
- Endpoint `/health` pour vérifier la disponibilité de l'application.

Une stratégie de sauvegarde, de restauration et de gestion des erreurs sera documentée.

SQLite sera utilisé pour le développement local. Son utilisation dans le cloud nécessitera un stockage persistant compatible. PostgreSQL pourra être envisagé pour une architecture de production nécessitant plusieurs instances et une meilleure disponibilité.

## 🚀 Installation et lancement

### Prérequis

- Python 3.10 ou supérieur.
- Git.
- Un environnement de développement, par exemple VS Code.

### Cloner le projet

```bash
git clone https://github.com/NasiraNaiby/TaskManager-.git
cd TaskManager-
```

### Créer un environnement virtuel

```bash
python -m venv .venv
```

Windows :

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux / macOS :

```bash
source .venv/bin/activate
```

### Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

### Migrations de la base de données

Après la configuration de SQLAlchemy et d'Alembic :

```bash
alembic upgrade head
```

Cette commande applique les migrations disponibles jusqu'à la dernière révision.

Pour créer une nouvelle migration après une modification des modèles :

```bash
alembic revision --autogenerate -m "Description de la modification"
```

Les migrations générées doivent être vérifiées et testées avant leur application.

### Lancer le serveur

```bash
python -m uvicorn app.main:app --reload
```

Application : http://127.0.0.1:8000

Swagger : http://127.0.0.1:8000/docs

### Exécuter les tests

Lorsque les tests seront implémentés :

```bash
python -m pytest
```



## 🎓 Objectifs pédagogiques

Ce projet est réalisé dans le cadre de ma formation en développement Back-End.

Il me permettra de mettre en pratique les compétences suivantes :

- Développement d'une API REST.
- Architecture logicielle et règles métier.
- Modélisation et gestion des bases de données.
- Utilisation d'un ORM et des migrations.
- Authentification et autorisation.
- Sécurité des applications web.
- Tests unitaires et TDD.
- Git et méthodologie agile.
- Optimisation des performances.
- Numérique responsable.
- Déploiement Cloud et monitoring.

## 📍 État du projet

Projet en cours de développement.

Les fonctionnalités, technologies et stratégies présentées dans ce document décrivent le périmètre prévu. Leur implémentation et leur validation seront réalisées progressivement.

La priorité est de développer un MVP fonctionnel, sécurisé, testé et maintenable avant d'ajouter des fonctionnalités complémentaires.
