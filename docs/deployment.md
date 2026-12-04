# Stratégie de déploiement Cloud — Azure

## 1. Objectif

Héberger Task Manager API dans un environnement Cloud sécurisé, accessible et supervisé, adapté aux besoins du MVP.

## 2. Architecture cible

| Service | Responsabilité |
|---|---|
| Azure App Service | Hébergement de l'API FastAPI |
| Stockage persistant | Conservation de la base SQLite |
| Azure Blob Storage | Stockage externe des sauvegardes |
| Azure Monitor | Supervision et alertes |

## 3. Justification des choix

Azure App Service permet d'héberger l'application sans administrer directement un serveur.

SQLite est conservé pour sa simplicité, son faible coût et son adéquation avec les besoins du MVP. La compatibilité du stockage persistant avec les mécanismes de verrouillage de SQLite devra être vérifiée avant le déploiement.

## 4. Procédure de déploiement prévue

1. Créer une instance Azure App Service.
2. Configurer l'environnement Python.
3. Déployer le code depuis GitHub.
4. Installer les dépendances depuis requirements.txt.
5. Configurer SECRET_KEY dans les variables d'environnement.
6. Configurer le stockage persistant de la base.
7. Exécuter les migrations avec Alembic.
8. Démarrer l'application FastAPI.
9. Vérifier les endpoints /health et /docs.
10. Configurer la supervision.

## 5. Sécurité

- Communications sécurisées par HTTPS.
- Authentification par JWT.
- Hachage des mots de passe avec Argon2.
- Isolation des données par utilisateur.
- Protection des secrets dans les variables d'environnement.
- Restriction des accès à la base SQLite et aux sauvegardes.
- Absence de secrets et de données sensibles dans les logs.

## 6. Disponibilité et résilience

Le MVP prévoit une seule instance applicative afin de limiter les problèmes de concurrence liés à SQLite.

Les mécanismes suivants sont prévus :

- Surveillance de la disponibilité via /health.
- Sauvegarde quotidienne de la base.
- Conservation externe des sauvegardes.
- Vérification de leur intégrité.
- Restauration en cas d'incident.

Les scripts locaux disponibles sont :

- app/scripts/backup.py
- app/scripts/restore_test.py

Une sauvegarde quotidienne correspond à un objectif de perte maximale de données de 24 heures (RPO), sous réserve du bon fonctionnement des sauvegardes.

## 7. Monitoring

Azure Monitor permettra de surveiller :

- La disponibilité de l'application.
- Les temps de réponse.
- Le nombre de requêtes.
- Les erreurs HTTP 5xx.
- La consommation CPU et mémoire.

Des alertes pourront être configurées en cas d'indisponibilité ou d'augmentation des erreurs.

## 8. Haute disponibilité et redondance

L'architecture actuelle ne garantit pas une haute disponibilité, car elle repose sur une instance unique et une base SQLite.

Une évolution future pourrait intégrer :

- Azure Database for PostgreSQL.
- Plusieurs instances applicatives.
- Réplication de la base de données.
- Répartition de charge.
- Sauvegardes automatisées.

Cette évolution n'est pas nécessaire au périmètre actuel du MVP.

## 9. Numérique responsable

- Dimensionnement des ressources selon les besoins réels.
- Architecture monolithique modulaire.
- Pagination des résultats.
- Optimisation des requêtes par les index.
- Absence de services inutiles.
- Limitation des coûts et de la consommation de ressources.

## 10. État actuel

Cette documentation présente une stratégie de déploiement prévisionnelle.

Le déploiement Azure n'a pas encore été réalisé. Les mécanismes de sauvegarde, de test de restauration et de journalisation sont disponibles localement. La configuration Cloud, les alertes et les sauvegardes automatisées restent à mettre en œuvre.