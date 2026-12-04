# Architecture technique — Task Manager API

## 1. Architecture générale

Le projet repose sur une architecture monolithique modulaire organisée en couches afin de séparer les responsabilités et de faciliter les tests, la maintenance et l'évolution du code.

```mermaid
flowchart TD
    U[Utilisateur - Swagger UI] -->|HTTPS / REST| A[FastAPI - Routers]
    A --> S[Services - Logique métier]
    A --> R[Repositories]
    A --> SEC[Sécurité - JWT et Argon2]
    A --> V[Schemas - Pydantic]
    S --> M[Modèles SQLAlchemy]
    SEC --> R
    R --> M
    M --> D[(SQLite)]
    AL[Alembic - Migrations] --> D
```

## 2. Responsabilités des couches

| Couche | Responsabilité |
|---|---|
| Routers | Gestion des requêtes HTTP et des réponses |
| Services | Application des règles métier |
| Repositories | Accès aux données |
| Models | Modélisation des entités et des relations |
| Schemas | Validation des données |
| Security | Authentification et contrôle des accès |
| Database | Connexion et gestion des sessions |
| Alembic | Versionnement du schéma de la base |

## 3. Justification

Cette architecture respecte le principe de séparation des responsabilités et facilite les tests unitaires sans dépendance directe à la base de données.

Le choix d'un monolithe modulaire est adapté à la taille du MVP. Il évite la complexité inutile des microservices et limite les ressources nécessaires au déploiement.

Swagger UI permet d'utiliser et de tester l'API sans développer une interface frontend supplémentaire, conformément au périmètre du projet.